# Schrödinger's Market MCP Server (`v2.1.0`)

**Institutional Market Structure. Cryptographically Verified.**

[![Glama Grade A](https://img.shields.io/badge/Glama-Grade%20A%20(5%2F5%20Semantics)-10b981)](https://glama.ai/mcp/connectors/io.github.Rusty-Ricardo-Barnhill/schrodingers-market-mcp)
[![Transport](https://img.shields.io/badge/MCP%20Transport-Streamable%20HTTP-00f0ff)](https://docs.schrodingersmarket.com/api/mcp/)
[![Auth](https://img.shields.io/badge/Auth-OAuth%202.1%20%2B%20PKCE%20%7C%20X--API--Key-b026ff)](https://docs.schrodingersmarket.com/api/auth/)
[![Latency](https://img.shields.io/badge/Indexed%20REST-24.1%20ms%20p50-22c55e)](https://docs.schrodingersmarket.com/api/rest/)

**Schrödinger's Market** is built for systematic traders, quant developers, and AI-native finance builders who need institutional market structure without five-figure legacy terminals. We deliver audit-grade, OPRA-compliant derived options telemetry, NY Fed repo plumbing, and SEC EDGAR dilution surveillance. Every point-in-time snapshot is cryptographically sealed with a SHA-256 hash. All data is served natively to both human desks and AI agents via OAuth 2.1 MCP and REST APIs.

> **Outgrown flaky `yfinance` scrapers?** Connect ChatGPT, Claude Web, Claude Desktop, or Cursor IDE in 60 seconds. Inspect live commercial-clean outputs at [schrodingersmarket.com/start-here/](https://www.schrodingersmarket.com/start-here/), start a **7-day free trial**, or sample pay-per-call via **Glama Router**.

*(Note: Schrödinger's Market is an independent quantitative market-structure telemetry platform and is unrelated to Schrödinger, Inc., `NASDAQ: SDGR`.)*

---

## Why Schrödinger's Market MCP

Most open-source financial MCP servers wrap brittle HTML scrapers, return noisy stock quotes, leak look-ahead bias into historical tables, or expose builders to raw OPRA redistribution liability ($1,500–$2,000/mo non-display fees). Legacy enterprise terminals cost $25,000+ per year.

Schrödinger's Market owns the verifiable middle:

* **Options & OPEX Structure (63 Liquid Nodes / 8 Macroeconomic Sleeves):** Two-way dealer positioning regimes (`VANNA_DRIFT`, `DIRECTIONAL_UNWIND`), 30-day OPEX-cycle Desk Posture, and quarterly JP Morgan Collar Trade (`JHEQX`) resets. Air-gapped derived analytics stay strictly within OPRA market data policy boundaries.
* **NY Fed Repo Plumbing (8:00 a.m. ET Release):** Automated `SOFR–IORB` spreads, 99th-percentile tail funding stress, Standing Repo Facility (`SRF`) draws, and `ON RRP` balances.
* **SEC EDGAR Dilution Sentinel:** Real-time surveillance of Form `424B5` ATM equity offerings, Form `S-3ASR` automatic shelf registrations (separated from active dilution to eliminate false alarms), 1/3 public-float baby-shelf caps, Form `8-K` shocks, and discretionary Form `4` insider buys.
* **Cryptographic Point-in-Time Provenance:** Daily `16:35 ET` snapshots seal into `manifest.sha256` and `chain_ledger.jsonl` (Genesis `2026-12-18`). Silent historical edits and look-ahead bias are mathematically impossible.
* **Production Latency:** Sub-25 ms indexed query latency (`24.1 ms` p50 on `/api/v1/regime-state`) over Streamable HTTP (`/mcp`). Legacy `/sse` transport is retired.

---

## Available MCP Tools (7 Structured Tools · 5/5 Parameter Semantics)

| Tool Name | Domain Pillar | Deterministic Output |
| :--- | :--- | :--- |
| `get_public_regime_state` | Options & OPEX | Two-way tactical triggers (`VANNA_DRIFT`, `DIRECTIONAL_UNWIND`), 30-day OPEX-cycle Desk Posture across 63 nodes, trailing 72h freshness, and latest SHA-256 verification seal. |
| `get_fed_plumbing` | NY Fed Plumbing | Latest NY Fed `SOFR`, `SOFR–IORB` context, Standing Repo Facility (`SRF`) draws, and `ON RRP` balances sorted newest-first. |
| `get_edgar_catalysts` | SEC EDGAR Dilution | Real-time Form `424B5` ATM equity offerings, `S-3ASR` automatic shelves, baby-shelf cap flags, `8-K` shocks, and discretionary Form `4` buys with SEC.gov links. |
| `get_structural_calendar` | OPEX & Collars | Forward 60-day Tier-1 macro prints (`CPI`, `PCE`, `FOMC`, `NFP`), quarterly JP Morgan Collar Trade (`JHEQX`) resets, and Monthly / Quad Witching OPEX windows. |
| `get_tracked_universe` | Core Catalog | Curated 63-ticker liquid U.S. equity and ETF universe organized across **8 macroeconomic sleeves** (`AVGO` & `ORCL` included). |
| `compute_options_greeks` | Quant Physics | Deterministic Black-Scholes first- and second-order Greeks (`Delta`, `Gamma`, `Vega`, `Theta`, `Vanna`, `Charm`). |
| `calculate_kelly_sizing` | Risk Math | Deterministic Fractional Kelly optimal bankroll sizing. |

---

## Verify Before Connecting

* **Live AI Preview & Sandbox:** https://www.schrodingersmarket.com/start-here/
* **SHA-256 Audit Ledger (14-Day Chain):** https://www.schrodingersmarket.com/audit/
* **SEC EDGAR Dilution Radar:** https://www.schrodingersmarket.com/edgar-radar/
* **Protocol Docs & `llms.txt`:** https://docs.schrodingersmarket.com/
* **Interactive OpenAPI / Swagger UI:** https://api.schrodingersmarket.com/docs

---

## Quickstart

### Track 1: ChatGPT & Claude Web — 1-Click OAuth 2.1 (`02_Operator` $79/mo · 7-Day Free Trial)

No local scripts, JSON files, or static API keys required.

1. Start a 7-day free trial at https://www.schrodingersmarket.com/start-here/.
2. Add our hosted Streamable HTTP MCP endpoint inside ChatGPT or Claude Web Connectors:
   `https://api.schrodingersmarket.com/mcp`
3. Select **OAuth**, enter your account email on the consent screen, and paste the 6-digit OTP emailed to your inbox (RFC 9728 / RFC 8414 / PKCE S256 / CIMD).
4. Optional: Link the private Telegram **Filing & Fed Radar** channel inside https://www.schrodingersmarket.com/operators-terminal/.

---

### Track 2: Cursor IDE, Claude Desktop & Production REST (`03_Architect` $199/mo · 7-Day Free Trial)

Built for automated research pipelines, point-in-time backtesting, and agentic IDEs. Retrieve your private `X-API-Key` inside https://www.schrodingersmarket.com/operators-terminal/.

#### Cursor IDE (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "schrodingers-market": {
      "url": "https://api.schrodingersmarket.com/mcp",
      "headers": {
        "X-API-Key": "aegis_YOUR_ARCHITECT_KEY"
      }
    }
  }
}
```

#### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "schrodingers-market": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.schrodingersmarket.com/mcp",
        "--header",
        "X-API-Key: aegis_YOUR_ARCHITECT_KEY"
      ]
    }
  }
}
```

#### Sub-25 ms REST API & Sealed Point-in-Time Historical Archives (`60 RPM`)

```bash
# Indexed live regime telemetry (~24.1 ms p50)
curl -s "https://api.schrodingersmarket.com/api/v1/regime-state" \
  -H "X-API-Key: aegis_YOUR_ARCHITECT_KEY"

# List all cryptographically sealed trade dates (Genesis 2026-12-18)
curl -s "https://api.schrodingersmarket.com/api/v1/archive" \
  -H "X-API-Key: aegis_YOUR_ARCHITECT_KEY"

# Fetch a specific historical snapshot + SHA-256 seal.json receipt (zero look-ahead bias)
curl -s "https://api.schrodingersmarket.com/api/v1/archive/2026-12-24" \
  -H "X-API-Key: aegis_YOUR_ARCHITECT_KEY"
```

---

## Example Agent Prompts

* *"Pull today's NY Fed SOFR–IORB spread, Standing Repo Facility usage, and ON RRP balance. Flag any quarter-end or tail-rate funding stress."*
* *"Screen the 63-ticker universe for SEC Form 424B5 ATM equity offerings, S-3ASR shelf registrations, and Form 8-K shocks over the past 7 days."*
* *"Return the current two-way OPEX-cycle regime posture, separate upside Vanna/Charm setups from directional unwinds, and verify the latest SHA-256 audit seal."*

---

## Compliance, Security & Scope

* **OPRA Market Data Policy:** Runs strictly in `COMMERCIAL_CLEAN_AIRGAPPED` mode (`GET /health`). Zero raw OPRA quotes, exchange tick dumps, or VIX prints cross into commercial APIs or MCP outputs.
* **Read-Only Security (`mcp:read`):** Self-contained OAuth 2.1 + PKCE with 1-hour JWT access tokens, 30-day rotating refresh tokens, and isolated static `X-API-Key` headers. Zero brokerage credentials or order-execution permissions.
* **Pay-Per-Call Discovery:** Also available via **Glama Router** before committing to a monthly seat (`$79/mo` Operator or `$199/mo` Architect).
* **Disclaimer:** Quantitative market surveillance and research telemetry only. Not personalized investment advice. See [Privacy Policy](https://www.schrodingersmarket.com/privacy/) and [Terms of Service](https://www.schrodingersmarket.com/terms/).
