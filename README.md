# Sayyed Law Chamber — website

A static website for Sayyed Law Chamber, Lucknow (Advocate Sayyed Ali Hashmi and associates). It is plain HTML, CSS and JavaScript with no build step, so it can be hosted on GitHub Pages, Netlify or any web server.

## Structure

```
index.html                 Home: about, principal advocate, practice areas, team, blog preview, contact
blog/index.html            Blog ("Legal Insights") listing with category filters
blog/<slug>.html           Individual articles
assets/css/style.css       All styles
assets/js/main.js          Menu, disclaimer pop-up, scroll reveal, contact form, blog filters
assets/img/team/           Advocate photographs (see below)
tools/build.py             Regenerates every HTML page from the data in this one file
```

## Adding photographs

Each advocate shows a monogram placeholder until a photo is added. Save a portrait photo (about 4:5, e.g. 800×1000 px, JPG) with exactly these names and it appears automatically:

| Advocate | File |
|---|---|
| Sayyed Ali Hashmi | `assets/img/team/sayyed-ali-hashmi.jpg` |
| Fazal Haider Zaidi | `assets/img/team/fazal-haider-zaidi.jpg` |
| Mohd Faheem | `assets/img/team/mohd-faheem.jpg` |
| Mohd Dilshad Khan | `assets/img/team/mohd-dilshad-khan.jpg` |
| Al Shifa | `assets/img/team/al-shifa.jpg` |
| Arbiya Khan | `assets/img/team/arbiya-khan.jpg` |

## Adding a blog post

1. In `tools/build.py`, add an entry to `POSTS` (slug, category, title, excerpt, date, read time) and the article body to `ARTICLES[slug]`.
2. Run `python3 tools/build.py`. This rewrites the home page, the blog listing and every article page.

Team members, practice areas and contact details are edited in the same file.

## Contact form

The site has no server, so the consultation form opens the visitor's email app with a message addressed to legalsayyed@gmail.com. To receive submissions directly, connect it to a form service (for example Netlify Forms or Formspree).

## Bar Council compliance

Rule 36 of the Bar Council of India Rules prohibits advertising and solicitation by advocates. For that reason the site shows a disclaimer pop-up on the first visit and leaves out testimonials, success rates and fee offers.
