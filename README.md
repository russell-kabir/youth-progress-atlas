# Progress & Youth Data Atlas

Two static explorers (GitHub Pages, served from `docs/`) and a Shiny starter.

| Path | What it is |
|---|---|
| `docs/index.html` | **Atlas**: data behind *The Better Angels of Our Nature*, *Enlightenment Now* and *The Anxious Generation*. 23 charted series (OWID archive) + 30 mapped sources by book/chapter. |
| `docs/japan/index.html` | **Japan Youth Trends Workbench**: break-year (default 2012) slopes for Japan vs. peers; upload long-form CSVs (`indicator,group,year,value,source`); US⇄Japan source map; outlet crosswalk (Substack / Psychology Today / 教英ブログ). |
| `shiny/` | Shiny version of both, reading the same tidy CSVs. |
| `scripts/build_series.py` | Rebuilds `docs/series.json` and `docs/series_long.csv` from a clone of `owid/owid-datasets`. |

## Publish
Settings → Pages → Deploy from branch → `main`, folder `/docs`.
Site: `https://<user>.github.io/youth-progress-atlas/` (Japan page at `/japan/`).

## Rebuild data
```bash
git clone --depth 1 https://github.com/owid/owid-datasets.git
python3 scripts/build_series.py owid-datasets docs
cp docs/series_long.csv shiny/data/
```

## Data and caveats
- Charted series: Our World in Data archive (github.com/owid/owid-datasets), CC BY; each chart credits its original source.
- Archive vintage (mostly 2017–2022); refresh from live OWID charts for current values.
- OWID archive "Suicide rates by sex and age (IHME, 2019)": age-band columns are scrambled across years, so only age-standardised rates are used.
- The workbench never uploads data; user CSVs stay in the browser (localStorage).
