#!/usr/bin/env python3
"""
Schrödinger's Market SHA-256 Hash-Chain Verifier (Zero Dependencies)
====================================================================
Independently verifies append-only point-in-time provenance seals generated
daily at 16:35 ET by Schrödinger's Market:

  chain_hash[t] = SHA256(f"{prev_chain_hash}|{trade_date}|{public_clean_bundle_sha256}")

Specification: https://docs.schrodingersmarket.com/governance/sha256-audit/
Live Ledger  : https://www.schrodingersmarket.com/audit/

Usage:
  python3 examples/verify_sha256_chain.py --demo
  python3 examples/verify_sha256_chain.py --ledger chain_ledger.jsonl
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path


def compute_chain_hash(prev_hash: str, trade_date: str, bundle_sha256: str) -> str:
    payload = f"{prev_hash}|{trade_date}|{bundle_sha256}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def verify_records(records: list[dict], genesis_seed: str = "GENESIS") -> tuple[bool, str]:
    if not records:
        return False, "Ledger is empty."
    prev_hash = genesis_seed
    for idx, entry in enumerate(records, 1):
        trade_date = str(entry["trade_date"])
        bundle_hash = str(entry["public_clean_bundle_sha256"])
        expected = compute_chain_hash(prev_hash, trade_date, bundle_hash)
        actual = str(entry["chain_hash"])
        if actual != expected:
            return (
                False,
                f"TAMPER DETECTED at entry #{idx} ({trade_date}): expected {expected[:16]}..., got {actual[:16]}...",
            )
        prev_hash = actual
    return True, f"VERIFIED {len(records)}/{len(records)} sequential SHA-256 seals cleanly (tip: {prev_hash[:16]}...)."


def run_demo() -> int:
    print("Running self-contained SHA-256 chain & tamper-detection demo...")
    demo_bundles = [
        ("2026-12-18", hashlib.sha256(b'{"regime":"CHOP_PIN_FARM","stand_down_pct":78.5}').hexdigest()),
        ("2026-12-21", hashlib.sha256(b'{"regime":"CHOP_PIN_FARM","stand_down_pct":81.0}').hexdigest()),
        ("2026-12-22", hashlib.sha256(b'{"regime":"CATALYST_COMPRESSION","stand_down_pct":84.1}').hexdigest()),
    ]
    records = []
    prev = "GENESIS"
    for dt, bhash in demo_bundles:
        ch = compute_chain_hash(prev, dt, bhash)
        records.append({"trade_date": dt, "public_clean_bundle_sha256": bhash, "chain_hash": ch})
        prev = ch

    ok, msg = verify_records(records)
    print(f"  [Intact Ledger]  -> {'PASS' if ok else 'FAIL'}: {msg}")
    assert ok

    # Simulate retroactive tampering on Day 1
    tampered = [dict(r) for r in records]
    tampered[0]["public_clean_bundle_sha256"] = hashlib.sha256(b'{"regime":"FAKE_RETROACTIVE_CALL"}').hexdigest()
    ok2, msg2 = verify_records(tampered)
    print(f"  [Tampered Day 1] -> {'PASS' if not ok2 else 'FAIL'}: {msg2}")
    assert not ok2
    print("Demo passed: any retroactive edit breaks the hash chain immediately.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Schrödinger's Market SHA-256 chain_ledger.jsonl")
    parser.add_argument("--ledger", help="Path to chain_ledger.jsonl")
    parser.add_argument("--demo", action="store_true", help="Run built-in verification & tamper-detection demo")
    args = parser.parse_args()

    if args.demo:
        return run_demo()

    if not args.ledger:
        parser.print_help()
        return 1

    path = Path(args.ledger)
    if not path.exists():
        print(f"[ERROR] File not found: {path}")
        return 1

    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    ok, msg = verify_records(records)
    print(f"[{'PASS' if ok else 'FAIL'}] {msg}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
