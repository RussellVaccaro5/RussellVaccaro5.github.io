---
layout: page
title: Russell Vaccaro
permalink: /
---

I work in technical software sales, with a focus on turning complex products into
clear customer outcomes. This is where I write about technical go-to-market,
startups, and deliberate practice in sales.

[LinkedIn](https://www.linkedin.com/in/russellvaccaro/) ·
[Email](mailto:russ@vaccaro.io) ·
[Explore the Lab]({{ site.lab_url }}/)

## What I focus on

- Technical GTM in cybersecurity, data, observability, DevOps, and cloud infrastructure
- Sales tools that make discovery, qualification, and account planning more rigorous
- Deliberate practice for technical sellers
- Building useful software with AI

## Selected projects

I use the [Lab]({{ site.lab_url }}/) to build focused browser tools for
sales practice, account strategy, learning, and personal knowledge management.

{% assign featured = site.data.projects | where: "featured", true %}
{% for project in featured %}- [{{ project.name }}]({{ site.lab_url }}{{ project.path }}) — {{ project.summary }}
{% endfor %}
[See all projects]({{ "/projects/" | relative_url }})
