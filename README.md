# Largest-Company-Revenue-Python

Offline analysis of the existing scraped company revenue snapshot, with rank validation, explicit USD-million units and industry totals. The original scraping notebook is preserved. The new workflow does not contact external websites. The snapshot is not current market data; industry totals cover listed companies only. Source licensing, date and comparability require verification. Requests and BeautifulSoup alone do not execute dynamic JavaScript.

## Reproduce

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

Automated checks run on GitHub Actions. Original exploratory assets are retained.
