# Autonomous AI Agent Prompt Recipes (Claude Desktop & Cursor)

Once connected to `https://api.schrodingersmarket.com/sse` via MCP, paste any of the prompts below into Claude Desktop or Cursor. Your agent will autonomously chain multiple tools and return a structured briefing.

---

## 1. Pre-Close Overnight Landmine Audit (3:45 PM ET)
> *"Run a pre-close overnight landmine check before 4:00 PM ET. Pull the AI Compute sleeve from our tracked universe, check if any of those tickers filed SEC EDGAR dilution or critical Form 8-K alerts in the last 7 days, check NY Fed SRF and SOFR plumbing for funding stress, and list every Tier-1 macro print or OPEX date over the next 14 days. Give me a plain-English Red/Yellow/Green summary."*

**Tool Chain:** `get_tracked_universe(sleeve="ai_compute")` -> `get_edgar_catalysts(days=7)` -> `get_fed_plumbing(limit=10)` -> `get_structural_calendar(days_ahead=14)`

---

## 2. Daily Trade-or-Wait Regime & SHA-256 Provenance Check
> *"Pull today's public regime state and latest SHA-256 seal. Tell me the current macro backdrop, what percentage of our 63 tracked tickers are flagged Stand Down / Chop, and which tickers (if any) are in an active breakout or catalyst window."*

**Tool Chain:** `get_public_regime_state()`

---

## 3. Options Greeks & Half-Kelly Risk Sizing
> *"Calculate first- and second-order Black-Scholes Greeks (including Vanna and Charm) for a 2-DTE call option with spot=580, strike=585, iv=0.19, rate=0.045. Then calculate the Half-Kelly optimal allocation assuming a 42% win probability and a 3:1 risk-reward ratio, and explain the Vanna vs. Charm tradeoff in plain English."*

**Tool Chain:** `compute_options_greeks(...)` -> `calculate_kelly_sizing(win_prob=0.42, payout_ratio=3.0, fractional_kelly=0.5)`

---

## 4. Sector-Specific SEC Dilution Hygiene Check
> *"Pull our High-Beta Liquidity & Crypto sleeve from the tracked universe, then check the last 30 days of SEC EDGAR filings for those tickers. Separate any active Form 424B5 prospectus supplements or Item 5.02 leadership departures from routine WKSI S-3ASR shelf housekeeping."*

**Tool Chain:** `get_tracked_universe(sleeve="reflexive_crypto_fintech")` -> `get_edgar_catalysts(days=30)`
