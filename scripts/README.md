# Scripts

Generators for files that are committed to the repo but made outside the Nuxt build. Run them from anywhere; paths resolve from the repo root.

`fix-shadcn-extends.mjs` is the shadcn workaround described in the main [README](../README.md#ui).

## Résumé downloads

The résumé text lives in [`app/data/resume.json`](../app/data/resume.json). The `/resume` page renders it, and the two downloads in `public/downloads/` are generated from it. **Regenerate all three together** whenever the data or the résumé page's print styles change, or the downloads fall out of step with the page. The summary's years-of-experience figure is computed from `careerStartYear` when the downloads are generated, so regenerate them each January too.

**PDF** is the `/resume` page printed from a production build, so it uses the site's print styles (white sheet, about two pages) and its font:

```bash
scripts/resume/build-pdf.sh                 # builds, then writes public/downloads/noel-lines-resume.pdf
SKIP_BUILD=1 scripts/resume/build-pdf.sh    # reuse an existing .output
scripts/resume/build-pdf.sh /tmp/test.pdf   # write somewhere else
```

Needs Chrome (set `CHROME` if it isn't in the macOS default location). Check the result is two pages before committing.

**Word** is built with python-docx and uses Calibri, so it renders the same wherever Word is installed:

```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/resume/requirements.txt
.venv/bin/python scripts/resume/build-docx.py   # writes public/downloads/noel-lines-resume.docx
```

(`.venv/` is not committed. Use any virtual environment you like.)

## Link-preview image

[`scripts/og/og.html`](og/og.html) is a template for `public/images/og-image.jpg` (1200×627): the hero portrait and gradients with the headline in Inter 650. Re-render it when the hero headline's look changes, so shared links match the site:

```bash
scripts/og/render.sh                 # writes public/images/og-image.jpg
scripts/og/render.sh /tmp/test.jpg   # write somewhere else
```

Needs Chrome, network access (Inter loads from Google Fonts) and macOS `sips`. The image keeps its URL, so LinkedIn, Slack and X show the old one until their caches expire. LinkedIn's Post Inspector can refresh that one sooner.
