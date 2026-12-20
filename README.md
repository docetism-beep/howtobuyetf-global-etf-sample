<p align="center">
  <img src="https://howtobuyetf.com/assets/etflogo.png" alt="HowToBuyETF logo" width="110" height="110">
</p>

<h1 align="center">HowToBuyETF — Global ETF MCP Server &amp; Data API</h1>

<p align="center">
  Hosted MCP server (<code>https://howtobuyetf.com/mcp</code>) and a 16-endpoint read-only ETF Data API
  covering 11,500+ active ETFs across the US, UCITS and Asia-Pacific markets —
  with a 50-ETF sample dataset in this repository.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License: MIT"></a>
  <a href="https://registry.modelcontextprotocol.io/v0.1/servers?search=howtobuyetf"><img src="https://img.shields.io/badge/MCP%20Registry-com.howtobuyetf%2Fetf--data-4f39f5?style=flat-square" alt="Official MCP Registry: com.howtobuyetf/etf-data"></a>
  <a href="https://glama.ai/mcp/connectors/com.howtobuyetf/etf-data"><img src="https://img.shields.io/badge/Glama-listed-00bd7c?style=flat-square" alt="Listed on Glama"></a>
  <a href="sample_etfs.csv"><img src="https://img.shields.io/badge/Dataset-50%20ETFs-18181b?style=flat-square" alt="Dataset: 50 ETFs"></a>
  <a href="https://howtobuyetf.com/api.php"><img src="https://img.shields.io/badge/API-16%20endpoints-18181b?style=flat-square" alt="API: 16 endpoints"></a>
</p>

<p align="center">
  <a href="https://howtobuyetf.com/mcp-server.php">MCP Server</a> ·
  <a href="https://howtobuyetf.com/api.php">API Docs</a> ·
  <a href="https://howtobuyetf.com/pricing.php">Pricing</a> ·
  <a href="https://howtobuyetf.com/api/v1">API Base</a> ·
  <a href="https://howtobuyetf.com">howtobuyetf.com</a>
</p>

---

## At a glance

| | |
|---|---|
| **MCP endpoint** | `POST https://howtobuyetf.com/mcp` (Streamable HTTP, JSON-RPC 2.0) |
| **MCP auth** | `Authorization: Bearer <HowToBuyETF API key>` (or `X-API-Key`) |
| **MCP contents** | 8 tools + 2 resources; every tool call maps to one upstream API call on your own key |
| **REST API** | `https://howtobuyetf.com/api/v1` — 16 read-only GET endpoints, Bearer token, ETag caching |
| **Sample dataset** | 50 ETFs (20 US-listed + 20 UCITS substitutes + 10 Asia-Pacific / Europe) + alternatives |
| **Snapshot date** | 2026-12-20 |

**Contents:** [Connect via MCP](#connect-via-mcp) · [MCP tools & resources](#mcp-tools--resources) · [Sample files](#sample-files) · [Fields & provenance](#fields--provenance) · [Coverage snapshot](#coverage-snapshot-2026-12-20) · [Known gaps](#known-gaps) · [Get the full dataset](#get-the-full-dataset) · [License](#license)

---

## Connect via MCP

HowToBuyETF runs a **hosted, remote MCP server** — nothing to install or self-host.
Point any MCP-capable client at the endpoint and pass your HowToBuyETF API key.

**Claude Code**

```bash
claude mcp add howtobuyetf --transport http https://howtobuyetf.com/mcp \
  --header "Authorization: Bearer <your_api_key>"
```

**JSON config (Claude Desktop, Cursor, Cline, Windsurf and other `mcpServers`-style clients)**

```json
{
  "mcpServers": {
    "howtobuyetf": {
      "type": "http",
      "url": "https://howtobuyetf.com/mcp",
      "headers": { "Authorization": "Bearer <your_api_key>" }
    }
  }
}
```

- **Protocol versions:** `2025-06-18` (default), `2025-03-26`, `2024-11-05`.
- **Billing:** the MCP layer is free — calls use your own HowToBuyETF API key and count against your plan quota.
- **Discovery:** official MCP Registry name [`com.howtobuyetf/etf-data`](https://registry.modelcontextprotocol.io/v0.1/servers?search=howtobuyetf) · [Glama listing](https://glama.ai/mcp/connectors/com.howtobuyetf/etf-data) · [MCP server page](https://howtobuyetf.com/mcp-server.php).
- **API key:** [howtobuyetf.com/pricing.php](https://howtobuyetf.com/pricing.php) or [api-signup.php](https://howtobuyetf.com/api-signup.php) (plans start at $29/month; a 30-day integration key is available on request).

Example prompts that work out of the box:

- “Compare SPY, VOO and IVV on cost and risk metrics.”
- “Which UCITS ETF is a cheaper alternative to VOO?”
- “I'm a UK resident using IBKR with a Stocks &amp; ISA — screen ETFs for me.”
- “What are the top-10 holdings and sector exposure of QQQ?”

---

## MCP tools & resources

| Tool | What it does |
|---|---|
| `search_etfs` | Search or filter the global ETF directory by keyword, region, domicile, asset class, currency, UCITS status, TER or AUM |
| `screen_etfs` | Six-layer screening funnel: residency &amp; tax status, broker reachability, account type, share structure, budget, factor — ranked by net holding cost |
| `get_etf` | Full fund profile (identity, issuer, TER, AUM, yield, fee percentile, price provenance); optionally append the NAV series |
| `compare_etfs` | Compare 2–50 ETFs in one call, with optional cost and risk sections |
| `get_etf_performance` | Returns, volatility, max drawdown, Sharpe, Sortino, Calmar, beta, alpha, capture ratios, TTM yield |
| `get_etf_alternatives` | Cross-market substitutes (e.g. UCITS vs US-listed) ranked by match tier, with `ter_diff` |
| `get_etf_holdings` | Latest top-10 holdings snapshot plus derived sector / country exposure |
| `get_issuer` | Asset manager profile and its ETFs, or issuer search |

| Resource URI | What it returns |
|---|---|
| `howtobuyetf://meta/enums` | Allowed values and row counts for the filter dimensions |
| `howtobuyetf://methodology` | Data sourcing, conventions, return/risk formulas, missing-value semantics (does not consume quota) |

Missing values are `null` in API responses and MCP tool output — never guessed or zero-filled.

---

## Sample files

A clean, ready-to-inspect sample of the HowToBuyETF global ETF database: **20 US-listed ETFs**,
**20 UCITS substitutes** for the same exposures, and **10 Asia-Pacific / European listings**.

- **Snapshot date:** 2026-12-20
- **Source:** HowToBuyETF Open Platform API (`https://howtobuyetf.com/api/v1`)
- **Records:** 50 ETFs + 50 alternative-product sets

| File | Size | What it is |
|---|---:|---|
| [`sample_etfs.csv`](sample_etfs.csv) | 50 rows × 40 columns | Flat table of the 50 ETFs (UTF-8 with BOM, opens cleanly in Excel and pandas) |
| [`sample_etfs.json`](sample_etfs.json) | 50 objects + metadata | Same 50 ETFs with typed values, nested `estimated_fields`, and dataset metadata |
| [`sample_alternatives.json`](sample_alternatives.json) | 50 objects × up to 5 alternatives | Cheaper / substitute products per ETF with `match_reason` and `ter_diff` |
| [`datapackage.json`](datapackage.json) | Frictionless descriptor | Machine-readable package metadata for the three files above |
| [`schema.json`](schema.json) | Frictionless Table Schema | Column types and constraints for `sample_etfs.csv` |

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

- **MCP server (remote, hosted)** — 8 tools + 2 resources over Streamable HTTP:
  <https://howtobuyetf.com/mcp> · overview: <https://howtobuyetf.com/mcp-server.php>
- **Open Platform API** — 16 read-only endpoints, Bearer-token auth, ETag caching, incremental
  sync: <https://howtobuyetf.com/api.php>
  Plans start at **$29/month**; a 30-day integration key is available on request.
- **One-off cleaned snapshot — $49** (no API key, static CSV/JSON delivery, scoped once):
  <https://howtobuyetf.com/pricing.php#what-you-buy>
- Questions / custom universe: <client@howtobuyetf.com>

---

## License

The README, schema/package descriptors and validation scripts are released under the
[MIT License](LICENSE). The **sample data files** (`sample_etfs.csv`, `sample_etfs.json`,
`sample_alternatives.json`) are provided for evaluation and integration testing: you may use
them in your own product with attribution to **HowToBuyETF** (link back to
<https://howtobuyetf.com>). Redistributing the raw data as a standalone dataset, mirroring the
full database, or reselling it requires separate written permission — see
[DATA_NOTICE.md](DATA_NOTICE.md) and the license boundaries on
<https://howtobuyetf.com/pricing.php>.

**Not investment advice.** Data is aggregated from public sources and may be delayed or contain
errors; verify with the issuer before making investment decisions.
