# Company revenue analysis with Python

The web-scraping notebook collects company revenue data. A separate script analyses the saved snapshot offline. The script checks ranks and aggregates revenue in USD millions by industry. The totals only cover companies in the file. Before reusing the dataset, check the source date, licence and whether the figures are comparable.

## Run the analysis

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

GitHub Actions runs the same checks.
