---
layout: page
title: Writing
permalink: /writing/
---

{% if site.posts.size > 0 %}
{% for post in site.posts %}
- [{{ post.title }}]({{ post.url | relative_url }}) — {{ post.date | date: "%B %-d, %Y" }}
{% endfor %}
{% else %}
For notes on what I built and learned, see [Projects]({{ "/projects/" | relative_url }}).
{% endif %}
