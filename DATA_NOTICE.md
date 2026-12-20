# Data notice

This repository contains two kinds of material with different terms.

## 1. Code and documentation — MIT

The `README.md`, `LICENSE`, `datapackage.json`, `schema.json`, `CITATION.cff`, `scripts/` and
`.github/` files are released under the [MIT License](LICENSE).

## 2. Sample data files — evaluation license

The data files:

- `sample_etfs.csv`
- `sample_etfs.json`
- `sample_alternatives.json`

are a **sample** of the HowToBuyETF global ETF database, provided for evaluation, research and
integration testing.

**You may:**

- inspect, copy and modify the files locally;
- use the data in your own product, article or demo, with attribution to **HowToBuyETF**
  (a link back to <https://howtobuyetf.com>).

**You may not, without separate written permission:**

- redistribute or republish the raw data files as a standalone dataset or data product;
- mirror, scrape or rebuild the HowToBuyETF database from these files or the API;
- resell the data or pass it off as your own.

Commercial use of the full dataset is covered by the Open Platform API plans and the one-off
snapshot offer — see <https://howtobuyetf.com/pricing.php>. For licensing questions or a custom
universe, contact <client@howtobuyetf.com>.

## Provenance and accuracy

- Source: HowToBuyETF Open Platform API — <https://howtobuyetf.com/api/v1>.
- Snapshot date: 2026-12-20. The 50-product universe is fixed so snapshots stay comparable.
- Fields that are estimated or derived are flagged in each record's `estimated_fields` list and
  in the `*_source` columns (`rule_default` = estimated from market convention; `source` =
  collected per product). Sector/country exposure served by the API is derived from the
  disclosed top-10 holdings snapshot only.
- Missing values are `null` in JSON and blank in CSV — never `0`, never guessed.
- Prices are end-of-day, not real-time.

**Not investment advice.** Data is aggregated from public sources and may be delayed or contain
errors; verify with the issuer before making investment decisions.
