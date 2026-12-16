---
layout: page
title: Projects
permalink: /projects/
description: Practical tools for technical sales, deliberate practice, and personal knowledge management.
---

The [Lab]({{ site.lab_url }}/) is where I build focused browser tools.
Each project starts with a narrow problem and turns it into a repeatable workflow.

{% for project in site.data.projects %}
## [{{ project.name }}]({{ site.lab_url }}{{ project.path }})

**Problem:** {{ project.problem }}

**Built:** {{ project.built }}

**Learned:** {{ project.learned }}

{% endfor %}
