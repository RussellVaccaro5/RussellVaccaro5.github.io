"""Run against a local production build with Playwright and Chromium."""
import os
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / '_site'
SITE = 'https://russvaccaro.com/'
errors = []


def serve(route):
    url = urlsplit(route.request.url)
    assert url.hostname == urlsplit(SITE).hostname, route.request.url
    if url.path == '/api/auth/session':
        route.fulfill(json={'authenticated': False})
        return
    file = BUILD / url.path.lstrip('/')
    if file.is_dir():
        file /= 'index.html'
    assert file.is_file(), file
    route.fulfill(path=str(file))


def check_pages(page):
    for file in sorted(BUILD.rglob('*.html')):
        url = SITE + file.relative_to(BUILD).as_posix().removesuffix('index.html')
        page.goto(url)
        assert page.locator('main#main-content').count() == 1
        for width in (320, 390, 768, 1280):
            page.set_viewport_size({'width': width, 'height': 844})
            assert page.evaluate('document.documentElement.scrollWidth') <= width, (url, width)
        for href in page.locator('a[href]').evaluate_all('links => links.map(a => a.href)'):
            target = urlsplit(urljoin(url, href))
            if target.hostname == urlsplit(SITE).hostname:
                path = BUILD / target.path.lstrip('/')
                assert (path / 'index.html' if path.is_dir() else path).is_file(), (url, href)
                if target.fragment and target.path == urlsplit(url).path:
                    assert page.evaluate('id => !!document.getElementById(id)', target.fragment), href
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(SITE)
    for selector in ('.skip-link', '.brand', '.site-nav a'):
        page.keyboard.press('Tab')
        assert page.locator(selector).first.evaluate('e => e === document.activeElement'), selector
    page.locator('.theme-toggle').click()
    page.reload()
    assert page.locator('html').get_attribute('data-theme') == 'dark'
    assert any(c['name'] == 'rv-theme' for c in page.context.cookies())
    page.locator('.theme-toggle').click()


def new_page(browser):
    page = browser.new_page(color_scheme='light')
    page.set_default_timeout(5000)
    page.route('**/*', serve)
    page.on('pageerror', lambda error: errors.append(str(error)))
    return page


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = new_page(browser)
    check_pages(page)
    expected = {
        'sales/interview/', 'sales/meddpicc/', 'sales/pov-builder/',
        'tools/scratchpad/', 'reading/', 'learning/',
    }
    for path in ('', 'projects/'):
        page.goto(SITE + path)
        links = page.locator('main a[href^="https://lab.russvaccaro.com/"]').evaluate_all(
            'links => links.map(link => link.pathname.slice(1)).filter(Boolean)')
        assert set(links) == (expected if path else {p for p in expected if p.startswith('sales/')}), links
    assert (BUILD / 'feed.xml').is_file()
    assert not (BUILD / 'AGENTS.md').exists()
    assert not errors, errors
    browser.close()
    print('Personal site smoke checks passed')
