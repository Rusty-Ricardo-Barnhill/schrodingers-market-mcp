#!/usr/bin/env python3
"""
Schrödinger's Market Commercial REST API Quickstart (Zero Dependencies)
=======================================================================
Docs: https://docs.schrodingersmarket.com/api/rest/
Gateway: https://api.schrodingersmarket.com/

Usage:
  python3 examples/python_quickstart.py --public-only
  AEGIS_API_KEY="aegis_..." python3 examples/python_quickstart.py
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.schrodingersmarket.com"


def api_call(method: str, path: str, api_key: str = "", params: dict | None = None, body: dict | None = None) -> dict:
    url = BASE_URL + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"Accept": "application/json", "User-Agent": "schrodingers-market-mcp-quickstart/1.0"}
    if api_key:
        headers["X-API-Key"] = api_key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"HTTP {e.code} on {method} {path}: {err_body[:300]}") from e


def main() -> int:
    parser = argparse.ArgumentParser(description="Schrödinger's Market REST API Quickstart")
    parser.add_argument("--public-only", action="store_true", help="Only call public / and /health endpoints")
    args = parser.parse_args()

    print("1) Checking public gateway & health...")
    root_info = api_call("GET", "/")
    health = api_call("GET", "/health")
    print("   Gateway:", root_info.get("service"), "| Status:", root_info.get("status"))
    print("   Health :", health)

    if args.public_only:
        return 0

    api_key = os.getenv("AEGIS_API_KEY", "").strip()
    if not api_key:
        print("\n[INFO] Set AEGIS_API_KEY='aegis_...' to run authenticated endpoints, or pass --public-only.")
        print("       Keys are available at https://www.schrodingersmarket.com/operators-terminal/")
        return 1

    print("\n2) Fetching AI Compute & Hyperscaler sleeve from 63-node universe...")
    uni = api_call("GET", "/api/v1/universe", api_key=api_key, params={"sleeve": "ai_compute"})
    print("   Universe keys:", list(uni.keys()))

    print("\n3) Fetching last 7 days of SEC EDGAR catalysts...")
    edgar = api_call("GET", "/api/v1/edgar", api_key=api_key, params={"days": 7})
    filings = edgar.get("filings") or edgar.get("events") or []
    print(f"   SEC filings returned: {len(filings)}")

    print("\n4) Fetching NY Fed liquidity plumbing (SRF / SOFR / ON RRP)...")
    plumbing = api_call("GET", "/api/v1/plumbing", api_key=api_key, params={"limit": 5})
    print("   Plumbing keys:", list(plumbing.keys()))

    print("\n5) Fetching public regime state & latest SHA-256 audit seal...")
    regime = api_call("GET", "/api/v1/regime-state", api_key=api_key)
    print("   Regime keys:", list(regime.keys()))

    print("\n6) Computing stateless Black-Scholes first & second-order Greeks...")
    greeks = api_call(
        "POST",
        "/api/v1/math/greeks",
        api_key=api_key,
        body={"spot": 580.0, "strike": 585.0, "tte": 0.00548, "iv": 0.19, "rate": 0.045, "put_call": "C"},
    )
    print("   Greeks:", greeks)

    print("\n7) Computing Half-Kelly optimal allocation (42% win rate, 3:1 payout)...")
    kelly = api_call(
        "POST",
        "/api/v1/math/kelly",
        api_key=api_key,
        body={"win_prob": 0.42, "payout_ratio": 3.0, "fractional_kelly": 0.5},
    )
    print("   Kelly:", kelly)

    print("\n8) Fetching 5-state Bayesian Macro HMM & derived cross-asset plumbing...")
    macro = api_call("GET", "/api/v1/macro-regime", api_key=api_key, params={"history_days": 3})
    print("   Macro state:", (macro.get("bayesian_macro_hmm") or {}).get("dominant_state"))

    print("\n9) Fetching weekly >3-sigma Merton overnight jump profiles...")
    merton = api_call("GET", "/api/v1/merton-jumps", api_key=api_key, params={"sort_by": "jump_intensity", "limit": 5})
    print("   Top jump leaders:", [x["ticker"] for x in (merton.get("profiles") or [])])
    return 0


if __name__ == "__main__":
    sys.exit(main())
