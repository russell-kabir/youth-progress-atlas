# Progress & Youth Data Atlas (Shiny starter)

Two tabs mirroring the web pages:
1. **Three books** — 23 series from the OWID GitHub archive (github.com/owid/owid-datasets, CC BY), tagged by book and chapter.
2. **Japan workbench** — break-year slopes (default 2012) for Japan vs. peers; upload long-form CSVs (indicator, group, year, value, source).

Run: `shiny::runApp()` · Packages: shiny, bslib, ggplot2, dplyr, readr.
Static hosting: `shinylive::export(".", "docs")`, then GitHub Pages.

Data caveats
- Archive vintage (mostly 2017–2022). Refresh from live OWID charts for current values.
- OWID archive file "Suicide rates by sex and age (IHME, 2019)": the age-band columns are scrambled across years; only age-standardised rates are used.
- Ethnographic violent-death shares are single-site estimates with a placeholder year.
