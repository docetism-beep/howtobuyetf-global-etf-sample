<p align="center">
  <img src="https://howtobuyetf.com/assets/etflogo.png" alt="HowToBuyETF logo" width="110" height="110">
</p>

<h1 align="center">HowToBuyETF — Global ETF Sample Dataset (50 ETFs)</h1>

A clean, ready-to-inspect sample of the HowToBuyETF global ETF database: **20 US-listed ETFs**,
**20 UCITS substitutes** for the same exposures, and **10 Asia-Pacific / European listings**.

- **Snapshot date:** 2026-12-20
- **Source:** HowToBuyETF Open Platform API (`https://howtobuyetf.com/api/v1`)
- **Records:** 50 ETFs + 50 alternative-product sets

---

## Files

| File | Size | What it is |
|---|---:|---|
| [`sample_etfs.csv`](sample_etfs.csv) | 50 rows × 40 columns | Flat table of the 50 ETFs (UTF-8 with BOM, opens cleanly in Excel and pandas) |
| [`sample_etfs.json`](sample_etfs.json) | 50 objects + metadata | Same 50 ETFs with typed values, nested `estimated_fields`, and dataset metadata |
| [`sample_alternatives.json`](sample_alternatives.json) | 50 objects × up to 5 alternatives | Cheaper / substitute products per ETF with `match_reason` and `ter_diff` |

The 50-product universe is fixed so snapshots stay comparable over time.

| Group (`sample_group`) | Count | Examples |
|---|---:|---|
| `us_listed` | 20 | VOO, IVV, SPY, VTI, QQQ, VEA, VWO, BND, AGG, SCHD, GLD, TLT |
| `ucits_substitutes` | 20 | CSPX, SWDA, EIMI, SSAC, CNDX, IUSA, ISF, IB01, DAXEX |
| `asia_pacific_europe` | 10 | 069500 (Korea), CHSPI (Switzerland), FR0007054358 (France), GB00B00FHZ82 (UK) |

---

## Quick look: VOO vs CSPX (same S&P 500 exposure, different market)

| Field | VOO | CSPX |
|---|---|---|
| ISIN | US9229083632 | IE00B5BMR087 |
| Domicile / UCITS | US / false | Ireland / true |
| TER / fee percentile (peer) | 0.03% / 0.1 | 0.07% / 3.9 |
| AUM (USD) | $1.00T | $150.6B |
| Last price / `price_asof` / `price_source` | 670.70 / 2026-12-18 / eastmoney | 774.32 / 2026-12-17 / eastmoney |

Distribution policy: VOO `dist` (`distribution_policy_source: rule_default` — estimated from US
market convention), CSPX `acc` (`source` — collected per product). The full 50-row table also
contains `tracking_index`, `ter_percentile`, `peer_group`, `price_lag_days`, 52-week range and
alternative products.

---

## Fields & provenance

Each ETF record contains:

`ticker, slug, name, isin, issuer, exchange, currency, domicile, asset_class, sub_class, region,
market_type, ucits, aum_usd, ter, ter_percentile, peer_group, peer_count, peer_avg_ter, ytd,
inception_year, distribution_policy, distribution_policy_source, replication, replication_source,
last_price, price_asof, price_source, price_lag_days, high_52w, low_52w, high_52w_asof,
shares_outstanding, shares_source, tracking_index, category_id, url, updated_at, estimated_fields`

### ESTIMATED / DERIVED markers

We label anything that is not directly disclosed by the issuer, so you never mistake a computed
value for a filed fact:

| Field | Marker | Meaning |
|---|---|---|
| `shares_outstanding` | `ESTIMATED / DERIVED` | Computed as AUM ÷ latest price. `shares_source` is `aum_nav` or `aum_nav_fx` (FX-converted). |
| `distribution_policy`, `replication` | `rule_default` = `ESTIMATED` | Non-European listings use market-convention defaults. `source` = collected per product (issuer / justETF). Check `distribution_policy_source` / `replication_source`. |
| `ter_percentile` | `DERIVED` | Fee percentile within peers sharing the same `category_id` (TER > 0). Lower = cheaper. |
| `estimated_fields` (array) | list | Names of fields in that record that carry an estimated/derived marker. |

Holdings-based sector/country exposure (available through the API, not included in these files)
is `DERIVED` from the disclosed **top-10 holdings snapshot only** (`exposure_basis:
top10_aggregation`) — it is not the full portfolio.

**Missing values are `null` in JSON and blank in CSV — never `0`, never guessed.**
`price_asof` is the trading day a quote belongs to and `price_lag_days` is the calendar-day gap
to today; prices are end-of-day, not real-time.

---

## Read it in Python

No dependencies required:

```python
import csv
import json

with open("sample_etfs.json", encoding="utf-8") as f:
    doc = json.load(f)

print(doc["meta"]["as_of"], doc["meta"]["count"], "ETFs")

for r in doc["data"]:
    if r["ticker"] in ("VOO", "CSPX"):
        print(r["ticker"], r["isin"], r["ter"], r["ter_percentile"],
              r["price_asof"], r["price_source"], r["estimated_fields"])

# Alternative products for one ETF
with open("sample_alternatives.json", encoding="utf-8") as f:
    alts = json.load(f)
voo_alt = next(x for x in alts["data"] if x["ticker"] == "VOO")
for a in voo_alt["alternatives"]:
    print(a["ticker"], a["ter"], a["match_reason"], a["ter_diff"])

# CSV (utf-8-sig strips the BOM)
with open("sample_etfs.csv", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["sample_group"] == "ucits_substitutes":
            pass
```

With pandas:

```python
import pandas as pd
df = pd.read_csv("sample_etfs.csv", encoding="utf-8-sig")
print(df[df["ticker"].isin(["VOO", "CSPX"])][["ticker", "isin", "ter", "ter_percentile", "price_asof"]])
```

---

## Coverage snapshot (2026-12-20)

Measured on the live database; denominators are active ETFs
(`status = 1 AND is_terminated = 0 AND is_etf = 1`):

| Dimension | Coverage |
|---|---:|
| Active ETFs (total records) | 11,500 (12,675) |
| Exchanges / issuers | 22 / 87 |
| ISIN | 91.3% |
| TER (expense ratio) | 85.9% |
| AUM (USD) | 91.9% |
| Inception year | 97.0% |
| Latest price + `price_asof` / `price_source` | 93.8% |
| Daily NAV series / performance metrics | 93.1% |
| Tracking index name | 61.6% |
| Top-10 holdings snapshot | 34.5% (3,973 ETFs) |
| Sector / country exposure (derived from top-10) | 34.3% (3,948 ETFs) |
| Alternative mapping (category, region, fee, size all present) | 9,336 ETFs |

## Known gaps

- **Official NAV and premium/discount** — not covered. The NAV series is adjusted market close
  (Yahoo), not the issuer's official NAV, so premium/discount cannot be derived.
- **Holdings are top-10 only** — sector/country exposure is derived from that partial snapshot.
- **No turnover, bid-ask spread, fund flows, or shares-change history.**
- **No CUSIP / SEDOL** — ISIN only.
- **No distribution composition (QDI / ROC)**, no ESG or factor scores.
- **Not real-time** — end-of-day data, typically T+1 trading day; some exchanges lag more.
- Market gaps: Korean listings (KRX) largely lack TER; Nordic, New Zealand, Singapore and
  leveraged products are blind spots for the public price source; Japan / Canada / Brazil
  partially lack AUM.

---

## Get the full dataset

- **Open Platform API** — 16 read-only endpoints, Bearer-token auth, ETag caching, incremental
  sync: <https://howtobuyetf.com/api.php>
  Plans start at **$29/month**; a 30-day integration key is available on request.
- **One-off cleaned snapshot — $49** (no API key, static CSV/JSON delivery, scoped once):
  <https://howtobuyetf.com/pricing.php#what-you-buy>
- Questions / custom universe: <client@howtobuyetf.com>

---

## License

Repository contents (README, sample files) are released under the [MIT License](LICENSE).
The sample data is provided for evaluation and integration testing: you may use it in your own
product with attribution to **HowToBuyETF** (link back to <https://howtobuyetf.com>).
Redistributing the raw data as a standalone dataset, mirroring the full database, or reselling
it requires separate written permission — see the license boundaries on
<https://howtobuyetf.com/pricing.php>.

**Not investment advice.** Data is aggregated from public sources and may be delayed or contain
errors; verify with the issuer before making investment decisions.
