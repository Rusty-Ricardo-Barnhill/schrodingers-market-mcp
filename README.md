# Schrödinger's Market — Official MCP Server & Market Microstructure Toolkit

[![Schrödinger's Market MCP connector](https://glama.ai/mcp/connectors/com.schrodingersmarket.api/schroedingers-market/badges/score.svg)](https://glama.ai/mcp/connectors/com.schrodingersmarket.api/schroedingers-market)


[![API Status](https://img.shields.io/badge/API-Commercial%20Air--Gapped-00f0ff?style=flat-square)](https://api.schrodingersmarket.com/)
[![Protocol](https://img.shields.io/badge/MCP-Streamable%20HTTP-b026ff?style=flat-square)](https://docs.schrodingersmarket.com/api/mcp/)
[![Docs](https://img.shields.io/badge/Docs-Institutional%20V2.2-22c55e?style=flat-square)](https://docs.schrodingersmarket.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate?style=flat-square)](LICENSE)

Connect **Claude Desktop**, **Cursor**, or any Python/TypeScript workflow directly to **Schrödinger's Market** via **Model Context Protocol (MCP Streamable HTTP)** and **REST**.

This repository contains ready-to-paste MCP client configurations, zero-dependency Python quickstart scripts, autonomous agent prompt recipes, and a standalone **SHA-256 hash-chain verifier** for auditing our daily point-in-time market regime seals.

---

## Why Schrödinger's Market?

Most financial APIs either drown AI agents in noisy raw quotes or rely on static, frictionless textbook formulas. Schrödinger's Market provides a **strictly air-gapped, commercial-clean data & quantitative physics gateway** built around three pillars:

1. **Public Federal & Regulatory Telemetry (Zero Exchange Quote Redistribution):**
   - **NY Fed Money-Market Plumbing:** Daily Standing Repo Facility (`SRF`), `SOFR`, and Overnight Reverse Repo (`ON RRP`) liquidity feeds.
   - **SEC EDGAR Catalyst Radar:** Automated `Form 8-K`, `Form 4`, and `S-3` / `424B5` dilution surveillance across **63 curated high-liquidity stocks and macro ETFs**—explicitly separating routine WKSI `S-3ASR` shelf housekeeping from genuine `424B5` dilution.
   - **60-Day Macro & OPEX Calendar:** Tier-1 economic releases (`CPI`, `PCE`, `FOMC`, `NFP`) merged with Monthly & Quad Witching OPEX dates.
2. **Cryptographically Sealed Regime Discipline:**
   - Every trading day at **16:35 ET**, public regime classifications (`CHOP_PIN_FARM` / `STAND DOWN`, `CATALYST_COMPRESSION`, `PIN_FARM_BROKEN_*`) are locked into an append-only **SHA-256 hash chain** (`chain_ledger.jsonl`) to prove zero look-ahead bias or retroactive editing.
3. **Stateless Derivatives & Risk Physics:**
   - Analytical Black-Scholes first- and second-order Greeks (`Delta`, `Gamma`, `Vega`, `Theta`, `Vanna`, `Charm`) and **Fractional Kelly** bankroll sizing—callable directly as MCP tools.

---

## Live Platform Surfaces

| Surface | URL | Purpose |
| :--- | :--- | :--- |
| **Main Market Radar** | https://www.schrodingersmarket.com | Plain-English dashboards for all 63 stocks, SEC alerts, Fed cash flows, and daily Trade-or-Wait logs. |
| **Institutional Docs** | https://docs.schrodingersmarket.com | Empirical 3-year OPEX study (`0-for-16` when VIX `< 16`), Vanna-to-Charm unwind physics, 5 production options data hygiene traps, and [`/llms.txt`](https://docs.schrodingersmarket.com/llms.txt). |
| **Live API & MCP Gateway** | https://api.schrodingersmarket.com | Dual-mode HTML/JSON root gateway, Swagger UI (`/docs`), Health (`/health`), REST (`/api/v1/*`), and MCP Streamable HTTP (`/mcp`). |

---

## 2-Minute MCP Setup (Claude Desktop & Cursor)

Grab your `X-API-Key` (`aegis_...`) from [www.schrodingersmarket.com/operators-terminal/](https://www.schrodingersmarket.com/operators-terminal/) (`03_Architect` tier).

### Claude Desktop (`configs/claude_desktop_config.json`)

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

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

### Cursor IDE (`configs/cursor_mcp.json`)

Add to `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global):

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

## All 7 Commercial-Clean MCP Tools & REST Endpoints

| MCP Tool | REST Endpoint | Description |
| :--- | :--- | :--- |
| `get_tracked_universe` | `GET /api/v1/universe` | Curated 63-ticker universe across 7 macro sleeves (`sleeve` filter optional). |
| `get_fed_plumbing` | `GET /api/v1/plumbing` | Daily NY Fed `SRF`, `SOFR`, and `ON RRP` liquidity tables. |
| `get_edgar_catalysts` | `GET /api/v1/edgar` | Live SEC EDGAR `8-K`, `Form 4`, and `S-3`/`424B5` alerts with direct SEC.gov links. |
| `get_structural_calendar` | `GET /api/v1/calendar` | Upcoming Tier-1 macro prints (`CPI`, `PCE`, `FOMC`, `NFP`) & Monthly OPEX dates. |
| `get_public_regime_state` | `GET /api/v1/regime` | Active macro backdrop, Stand-Down ratio, ticker regimes, and latest SHA-256 seal. |
| `compute_options_greeks` | `POST /api/v1/physics/greeks` | Stateless Black-Scholes `Delta`, `Gamma`, `Vega`, `Theta`, `Vanna`, and `Charm`. |
| `calculate_kelly_sizing` | `POST /api/v1/physics/kelly` | Stateless Fractional Kelly Criterion optimal capital allocation calculator. |

Rate limit: **60 RPM** sliding window per `X-API-Key`.

---

## Quickstart Scripts (Zero External Dependencies)

### 1. Ping Gateway & Run Authenticated Queries
```bash
# Public health check (no API key required)
python3 examples/python_quickstart.py --public-only

# Full authenticated workflow (universe, SEC filings, Fed plumbing, Greeks, Kelly)
export AEGIS_API_KEY="aegis_your_private_key_here"
python3 examples/python_quickstart.py
```

### 2. Independently Verify Our SHA-256 Audit Chain
```bash
# Run built-in cryptographic tamper-detection demo
python3 examples/verify_sha256_chain.py --demo

# Verify an exported chain_ledger.jsonl file
python3 examples/verify_sha256_chain.py --ledger path/to/chain_ledger.jsonl
```

### 3. Autonomous Agent Recipes
See [`examples/agent_prompts.md`](examples/agent_prompts.md) for copy-paste multi-tool prompts designed for Claude Desktop and Cursor (Pre-Close Overnight Landmine Audit, Fed Repo Stress Check, and Regime + Half-Kelly Sizing).

---

## Featured Empirical Research on `docs.schrodingersmarket.com`

- [3-Year Monthly OPEX Pinning & Decay Study (36 Cycles, 2024–2026)](https://docs.schrodingersmarket.com/microstructure/opex-dynamics/)
- [Production Options Data Hygiene: 5 Traps Textbooks Never Mention](https://docs.schrodingersmarket.com/microstructure/data-hygiene/)
- [Vanna-to-Charm Two-Stage Unwind Relay & Front-End Rates Gate](https://docs.schrodingersmarket.com/microstructure/vanna-charm-relay/)
- [Empirical Falsifications & Retired Models](https://docs.schrodingersmarket.com/microstructure/empirical-falsifications/)
- [SHA-256 Hash-Chained Audit Ledger Specification](https://docs.schrodingersmarket.com/governance/sha256-audit/)

---

## Disclaimer

Educational and quantitative research purposes only. Nothing in this repository or returned by `api.schrodingersmarket.com` constitutes financial or investment advice.
