#!/usr/bin/env python3
"""Brute-force check of a (v,k,t) covering design. Python 3, no dependencies.

Usage: python3 -I verify_cover.py V K T BLOCKFILE [--max-blocks N]

BLOCKFILE: one block per line, K distinct integers in 1..V separated by spaces or commas.
Prints one JSON line. Exit code 0 only when every t-subset of {1..V} lies in some block, every
block is well formed, no block is repeated and (with --max-blocks) there are at most N blocks.

Method: it walks over ALL C(V,T) subsets and looks for a block that contains each one, using
bit masks of the blocks through every point. It never builds a "covered" table the way the
search program does, so a bookkeeping bug in the search cannot hide here.
"""
import argparse
import hashlib
import json
import sys
from itertools import combinations
from math import comb


def check(v, k, t, text, max_blocks=None):
    errors = []
    blocks = []
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            block = [int(x) for x in line.replace(",", " ").split()]
        except ValueError:
            errors.append(f"line {number}: not integers")
            continue
        if len(block) != k:
            errors.append(f"line {number}: {len(block)} points, expected {k}")
        if len(set(block)) != len(block):
            errors.append(f"line {number}: repeated point")
        if any(x < 1 or x > v for x in block):
            errors.append(f"line {number}: point outside 1..{v}")
        blocks.append(frozenset(block))
    if not blocks:
        errors.append("no blocks")
    if len(set(blocks)) != len(blocks):
        errors.append(f"{len(blocks) - len(set(blocks))} repeated blocks")
    if max_blocks is not None and len(blocks) > max_blocks:
        errors.append(f"{len(blocks)} blocks, allowed at most {max_blocks}")

    uncovered, examples, seen = 0, [], 0
    if not errors:
        through = {p: sum(1 << i for i, b in enumerate(blocks) if p in b) for p in range(1, v + 1)}
        for subset in combinations(range(1, v + 1), t):
            seen += 1
            common = through[subset[0]]
            for p in subset[1:]:
                common &= through[p]
            if not common:
                uncovered += 1
                if len(examples) < 5:
                    examples.append(subset)
        if seen != comb(v, t):
            errors.append("internal: wrong number of subsets visited")
        if uncovered:
            errors.append(f"{uncovered} uncovered {t}-subsets")
    return {
        "v": v, "k": k, "t": t, "blocks": len(blocks), "subsets_checked": seen,
        "uncovered": uncovered, "examples": examples, "errors": errors[:20], "ok": not errors,
        "sha256": hashlib.sha256(text.encode()).hexdigest(),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("v", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("t", type=int)
    ap.add_argument("file")
    ap.add_argument("--max-blocks", type=int)
    a = ap.parse_args()
    if not 1 <= a.t <= a.k <= a.v:
        sys.exit("need 1 <= t <= k <= v")
    with open(a.file, encoding="utf-8-sig") as handle:
        result = check(a.v, a.k, a.t, handle.read(), a.max_blocks)
    print(json.dumps(result))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
