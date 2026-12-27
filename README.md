# Serdar Kadıoğlu 

* [Homepage](https://skadio.github.io/)
* [Brown CS](https://cs.brown.edu/people/faculty/skadiogl/)

## Agent exports

Edit the pages in `_pages/`. The checked-in exports work with GitHub Pages'
standard Jekyll build. Regenerate them with Python 3.10 or later.

```sh
python _scripts/export.py
python _scripts/verify.py
```

Commit `agent/`, `data/publications.json` and `llms.txt` with the source edits.
The GitHub Actions check regenerates and compares them on pushes and pull requests.
For automatic local generation, if you have no existing Git hooks, enable the
optional pre-commit hook with `git config --local core.hooksPath _scripts/hooks`.
The hook needs an executable bit on Unix and Python on PATH.

The text templates publish Markdown at `/index.md`, `/publications.md` and
equivalent paths, including directory aliases such as `/publications/index.md`.
Add descriptions for new pages in `_scripts/export.py`. The research catalog
preserves each bullet under its original topic, including repeated works.
Missing dates are omitted. Patent identifiers follow the source labels.

To validate production HTML, JSON-LD, the XML sitemap and Markdown aliases,
run `bundle exec jekyll build` with `JEKYLL_ENV=production` and then
`python _scripts/verify.py _site`. For a comparable public audit, run
`npx afdocs@0.18.7 check https://skadio.github.io/ --sampling deterministic --format json --score --verbose`.
