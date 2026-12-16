# russvaccaro.com

Russell Vaccaro's personal site, built with [Jekyll](https://jekyllrb.com/) and
the Minima theme and hosted by GitHub Pages.

## Local development

1. Install Ruby and Bundler.
2. Run `bundle install`.
3. Run `bundle exec jekyll serve`.
4. Open <http://localhost:4000>.

Pages live at the repository root. Add published articles to `_posts` using
Jekyll's `YYYY-MM-DD-title.md` filename convention. Site-wide navigation and
metadata are configured in `_config.yml`.

## Maintaining the site

Edit `_data/projects.yml` for project titles, canonical Lab paths and project notes. Homepage entries also need `featured: true` and a summary. Keep `lab_url` in `_config.yml` without a trailing slash.

The name links home. About and Projects come from `header_pages`. Writing appears automatically after the first published post. The Reading page links to the catalog until personal notes are available. Restore `reading.md` to `header_pages` when ready.

Minima's page and post templates use the local `_layouts/default.html`. Keep `assets/site.css`, `assets/theme.js` and `favicon.svg` aligned with the Lab's `src/styles/site.css`, `public/theme.js` and `public/favicon.svg`. Article styles belong in `assets/prose.css`. Run `bundle exec jekyll build` before browser checks.

## Theme and browser checks

The system color scheme is the default. Switching themes saves the selection locally and, on the two production hosts, sets a one-year secure `rv-theme` preference cookie scoped to russvaccaro.com. It contains only `light` or `dark`.

After a production build, run the following in a Python 3.12 virtual environment.

```sh
python -m pip install playwright==1.62.0
python -m playwright install chromium
python tests/smoke.py
```

Set `CHROMIUM` to use an existing browser executable. Tests serve built files directly through Playwright and check links, keyboard access, responsive widths and theme persistence.
