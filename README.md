# Schrödinger's Market — Institutional Positioning. Zero Tape Noise.

[![Schrödinger's Market MCP connector](https://glama.ai/mcp/connectors/com.schrodingersmarket.api/schroedingers-market/badges/score.svg)](https://glama.ai/mcp/connectors/com.schrodingersmarket.api/schroedingers-market)
[![mcptry](https://mcptry.com/badge/io.github.Rusty-Ricardo-Barnhill/schrodingers-market-mcp)](https://mcptry.com/servers/io.github.Rusty-Ricardo-Barnhill/schrodingers-market-mcp)
[![M8ven Score](https://m8ven.ai/badge/mcp/rusty-ricardo-barnhill/schrodingers-market-mcp)](https://m8ven.ai/mcp/rusty-ricardo-barnhill/schrodingers-market-mcp?s=readme)
[![Version](https://img.shields.io/badge/Release-v2.2.0%20(9%20Tools)-00f0ff?style=flat-square)](https://api.schrodingersmarket.com/health)
[![Protocol](https://img.shields.io/badge/MCP-Streamable%20HTTP%20%2B%20OAuth%202.1-b026ff?style=flat-square)](https://docs.schrodingersmarket.com/api/mcp/)
[![Docs](https://img.shields.io/badge/Docs-Inside%20the%20Aegis-22c55e?style=flat-square)](https://docs.schrodingersmarket.com/start/inside-the-aegis/)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate?style=flat-square)](LICENSE)

**Stop paying $25,000/year for legacy terminals—and stop feeding your AI brittle `yfinance` scrapers or noisy options sweeps where ~1 in 3 prints aren't even real directional bets.**

Schrödinger's Market delivers the highest signal-to-noise market intelligence on Earth at the best price in the world (**$79–$199/mo**). Inside our air-gapped **Aegis engine**, we reconcile 75,000+ daily OCC clearinghouse contracts, purge carry-box and multi-leg noise, run Bayesian macro regime and >3-sigma overnight jump math, and fuse it with official 8:00 a.m. ET NY Fed repo plumbing and live SEC EDGAR filings—sealed every afternoon at 4:35 PM ET into an append-only **SHA-256 hash chain**.

Whether you are a human operator in ChatGPT or Claude, a quant script hitting sub-25 ms JSON in Python, or an autonomous trading agent—if you transact for clean signal, you get institutional-grade answers in milliseconds.

* **Test 6 Live Feeds Free (No Card):** [schrodingersmarket.com/start-here/](https://www.schrodingersmarket.com/start-here/)
* **Verify Daily SHA-256 Proof:** [schrodingersmarket.com/audit/](https://www.schrodingersmarket.com/audit/)
* **Questions on Compliance, Security, or Multi-Seat Alignment?** [Start a conversation →](https://www.schrodingersmarket.com/contact-us/)

Connect **ChatGPT**, **Claude**, **Cursor IDE**, or **Python** directly to **Schrödinger's Market** over **Model Context Protocol (MCP Streamable HTTP)** and **sub-25 ms REST**.

Powered by the air-gapped **Aegis synthesis engine**—delivering **9 structured, Glama Grade A tools** spanning OCC-verified options positioning regimes, a 5-state **Bayesian Hidden Markov Model (HMM)** for macro regime detection, weekly **Merton Jump-Diffusion** overnight gap calibration, **NY Fed SOFR–IORB** repo plumbing, **SEC EDGAR Form 424B5 / S-3ASR** dilution surveillance, and deterministic Black-Scholes / Fractional Kelly math.

---

## Inside the Aegis: Institutional Positioning. Zero Tape Noise.

Most options tools treat financing boxes, multi-leg spreads, and unsettled intraday sweeps like real directional conviction. Inside our private vault, **Aegis** filters raw options noise before a single derived regime crosses the commercial boundary:

1. **Options & Whale Filter (OCC Clearinghouse Parity):** Reconciles **75,000+ official OCC clearinghouse contracts daily** across **63 liquid U.S. equities and ETFs (8 macroeconomic sleeves)**, stripping carry boxes, multi-leg complex order book packages, HFT churn, and unsettled ghost sweeps (~1 in 3 raw sweeps purged as noise).
2. **Bayesian 5-State Macro HMM & Systematic Cross-Asset Flows (`v2.2.0`):** Pure-NumPy Baum-Welch EM feeding an exact conjugate Dirichlet-Multinomial posterior (25,000 draws, 94% HDIs) paired with CTA moving-average distances, AI semiconductor dispersion, momentum-vs-min-vol pod degrossing, pension rebalance spreads, Yen carry momentum, and leveraged ETF EOD rebalance flags.
3. **Empirical Merton Jump-Diffusion Overnight Risk (`v2.2.0`):** Weekly calibration isolating >3-sigma overnight gaps (`lambda_j`, `mu_j`, `sigma_j`, 1-year base volatility, and directional tail skew) across all 63 active nodes.
4. **Freely Auditable Federal & Filing Plumbing:** Automated 8:00 a.m. ET **NY Fed** `SOFR–IORB` spreads, Standing Repo Facility (`SRF`), and `ON RRP` balances paired with real-time **SEC EDGAR** `Form 424B5`, `S-3ASR`, baby-shelf float caps, `Form 8-K`, and discretionary `Form 4` insider buys.
5. **Cryptographic Point-in-Time Proof:** Every trading day at **16:35 ET**, commercial-clean derived outputs seal into an append-only **SHA-256 hash chain** (`chain_ledger.jsonl` / `manifest.sha256`), guaranteeing zero look-ahead bias.

> **Air-Gapped Licensing Hygiene:** Raw exchange quotes, OPRA tick dumps, and raw sweep tapes never cross our commercial perimeter—eliminating $1,500–$2,000/mo in raw non-display exchange fees while preserving the purified positioning signal. Read the full specification in [**Inside the Aegis**](https://docs.schrodingersmarket.com/start/inside-the-aegis/).

---

## All 9 Commercial-Clean MCP Tools & REST Endpoints (`v2.2.0`)

| MCP Tool | REST Endpoint | Description |
| :--- | :--- | :--- |
| `get_tracked_universe` | `GET /api/v1/universe` | Curated 63-ticker universe across **8 macroeconomic sleeves** (`sleeve` filter optional). |
| `get_public_regime_state` | `GET /api/v1/regime-state` | Two-way positioning regimes (`VANNA_DRIFT`, `DIRECTIONAL_UNWIND`, `PIN_FARM`), 30-day OPEX Desk Posture, and latest SHA-256 seal. |
| `get_macro_regime_state` | `GET /api/v1/macro-regime` | **NEW (v2.2.0):** 5-state Bayesian Macro HMM posteriors (94% HDIs + persistence) + derived cross-asset systematic flow flags (CTA DMAs, pod degrossing, pension spreads, leveraged ETP accel). |
| `get_overnight_jump_profile` | `GET /api/v1/merton-jumps` | **NEW (v2.2.0):** Weekly-calibrated >3-sigma Merton Jump-Diffusion overnight gap frequency, mean gap %, jump volatility, and directional tail skew across 63 nodes. |
| `get_fed_plumbing` | `GET /api/v1/plumbing` | Daily NY Fed `SOFR–IORB` spreads, Standing Repo Facility (`SRF`), and `ON RRP` liquidity tables. |
| `get_edgar_catalysts` | `GET /api/v1/edgar` | Live SEC EDGAR `Form 424B5`, `S-3ASR`, `8-K`, and discretionary `Form 4` alerts with direct SEC.gov links. |
| `get_structural_calendar` | `GET /api/v1/calendar` | Forward 60-day schedule of Tier-1 macro releases (`CPI`, `PCE`, `FOMC`, `NFP`), quarterly `JHEQX` collar resets, and Monthly/Quad OPEX windows. |
| `compute_options_greeks` | `POST /api/v1/math/greeks` | Deterministic Black-Scholes first- and second-order Greeks (`Delta`, `Gamma`, `Vega`, `Theta`, `Rho`, `Vanna`, `Charm`, `Volga`). |
| `calculate_kelly_sizing` | `POST /api/v1/math/kelly` | Deterministic Full & Fractional Kelly optimal capital allocation calculator. |

**Point-in-Time Historical Archives (`03_Architect` REST):** `GET /api/v1/archive` and `GET /api/v1/archive/{trade_date}` return daily SHA-256 sealed JSON bundles for leak-free backtesting.

Rate limit: **60 RPM** sliding window per `X-API-Key` (**sub-25 ms** indexed REST latency).

---

## 60-Second Setup: OAuth 2.1 & Local MCP Clients

### Option 1: ChatGPT & Claude Web — 1-Click OAuth 2.1 (No API Key Required)
Available on `02_Operator` ($79/mo) and `03_Architect` ($199/mo), with a **7-day free trial** via [schrodingersmarket.com/start-here/](https://www.schrodingersmarket.com/start-here/).

1. Add Connector URL: `https://api.schrodingersmarket.com/mcp` (Authentication: **OAuth 2.1 + PKCE**, auto-discovered via `/.well-known/oauth-protected-resource`).
2. Enter your Schrödinger's Market email and paste the 6-digit verification code.
3. Run strictly read-only (`mcp:read`) market-structure queries directly in chat.

### Option 2: Claude Desktop (`configs/claude_desktop_config.json`)
Grab your `03_Architect` `X-API-Key` (`aegis_...`) from [www.schrodingersmarket.com/operators-terminal/](https://www.schrodingersmarket.com/operators-terminal/).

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
        "X-API-Key: aegis_your_private_key_here"
      ]
    }
  }
}
```

### Option 3: Cursor IDE (`configs/cursor_mcp.json`)

```json
{
  "mcpServers": {
    "schrodingers-market": {
      "url": "https://api.schrodingersmarket.com/mcp",
      "headers": {
        "X-API-Key": "aegis_your_private_key_here"
      }
    }
  }
}
```

---

## Live Platform Surfaces

| Surface | URL | Purpose |
| :--- | :--- | :--- |
| **Live 6-Tab AI Sandbox** | https://www.schrodingersmarket.com/start-here/ | Test live Aegis regimes, Bayesian Macro HMM, Merton overnight jumps, EDGAR, and NY Fed telemetry before starting a 7-day trial. |
| **SHA-256 Verification Ledger** | https://www.schrodingersmarket.com/audit/ | Public daily point-in-time hash chain sealed every trading day at 16:35 ET. |
| **Inside the Aegis Docs** | https://docs.schrodingersmarket.com/start/inside-the-aegis/ | Complete architecture, daily ET cadence, quantitative methodology, and [`/llms.txt`](https://docs.schrodingersmarket.com/llms.txt). |
| **Live API & MCP Gateway** | https://api.schrodingersmarket.com | Swagger OpenAPI UI (`/docs`), Health (`/health`), REST (`/api/v1/*`), and Streamable HTTP MCP (`/mcp`). |

---

## Quickstart Scripts (Zero External Dependencies)

```bash
# 1. Public health check (no API key required)
python3 examples/python_quickstart.py --public-only

# 2. Full authenticated workflow (9 tools / REST endpoints)
export AEGIS_API_KEY="aegis_your_private_key_here"
python3 examples/python_quickstart.py

# 3. Independently verify our SHA-256 point-in-time hash chain
python3 examples/verify_sha256_chain.py --demo
```

---

## Featured Technical Documentation (`docs.schrodingersmarket.com`)

- [Inside the Aegis: OCC Parity, Noise Filtering & Air-Gap Architecture](https://docs.schrodingersmarket.com/start/inside-the-aegis/)
- [3-Year Monthly OPEX Pinning & Decay Study (36 Cycles, 2024–2026)](https://docs.schrodingersmarket.com/microstructure/opex-dynamics/)
- [Production Options Data Hygiene: 5 Traps Textbooks Never Mention](https://docs.schrodingersmarket.com/microstructure/data-hygiene/)
- [Vanna-to-Charm Two-Stage Unwind Relay & Front-End Rates Gate](https://docs.schrodingersmarket.com/microstructure/vanna-charm-relay/)
- [SHA-256 Hash-Chained Audit Ledger Specification](https://docs.schrodingersmarket.com/governance/sha256-audit/)

---

## Disclaimer

Quantitative market research and educational telemetry only. Nothing in this repository or returned by `api.schrodingersmarket.com` constitutes personalized financial or investment advice.
