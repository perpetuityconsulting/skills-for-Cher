#!/usr/bin/env python3
"""Recompute every total in an invoice scope file and flag mismatches.
Usage: python3 check_totals.py scope.json   (see example.json for the format)"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP

def money(x): return D(str(x)).quantize(D("0.01"), ROUND_HALF_UP)
def fmt(x): return f"${x:,.2f}"

def main(path):
    s = json.load(open(path)); rate = D(str(s["hst_rate"])); bad = 0
    def check(label, got, stated):
        nonlocal bad
        if stated is None: print(f"  --  {label}: {fmt(got)} (nothing stated to compare)"); return
        ok = money(got) == money(stated); bad += not ok
        print(f"  {'OK ' if ok else 'ERR'}  {label}: computed {fmt(got)}" + ("" if ok else f", stated {fmt(money(stated))}"))
    b = s["buildout"]; sub = D(0); n = 0
    print("Buildout")
    for g in b["groups"]:
        t = sum((money(i["amount"]) for i in g["items"]), D(0)); sub += t; n += len(g["items"])
        check(f'group "{g["name"]}" ({len(g["items"])} items)', t, g.get("stated_total"))
    if b.get("stated_deliverable_count") is not None:
        ok = n == b["stated_deliverable_count"]; bad += not ok
        print(f"  {'OK ' if ok else 'ERR'}  deliverable count: {n}" + ("" if ok else f", stated {b['stated_deliverable_count']}"))
    check("subtotal before tax", sub, b.get("stated_total_before_tax"))
    hst = money(sub * rate); total = sub + hst
    check("HST", hst, b.get("stated_hst")); check("total with HST", total, b.get("stated_total_with_hst"))
    ms = b.get("milestones")
    if ms:
        parts = [money(total * D(str(m))) for m in ms]
        parts[-1] = total - sum(parts[:-1], D(0))
        stated = b.get("stated_milestone_amounts", [None] * len(parts))
        for i, p in enumerate(parts): check(f"milestone {i+1} (with HST)", p, stated[i])
    a = s.get("annual")
    if a:
        print("Annual platform")
        for k, d in a["options"].items():
            pay = money(D(str(a["stated_amount"])) / d)
            check(f"{k} before tax", pay, a.get("stated_payments_before_tax", {}).get(k))
            check(f"{k} HST", money(pay * rate), a.get("stated_hst", {}).get(k))
            print(f"       {k} with HST: {fmt(pay + money(pay * rate))}")
    print("\nAll checks passed." if not bad else f"\n{bad} problem(s) found.")
    return bad

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else print(__doc__) or 2)
