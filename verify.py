#!/usr/bin/env python3
# MIT License
#
# Copyright (c) 2026 The covering design contributors
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Verify the eight covering designs next to this script. Python 3.10+."""

from hashlib import sha256
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# (v, k, t) -> (number of distinct blocks, SHA-256 of the ASCII file with LF)
DESIGNS = {
    (31, 15, 7): (1033, "add57757679fb7562d853bbbf09d5fc1d26590057e17c817c65e2c19c1425778"),
    (31, 16, 7): (655, "b79902a84bbfaf821065bb183793a2cddd78c3682a416194248dc9323ebc0672"),
    (33, 17, 7): (657, "4b107a3ce04f37d70b5be65afb08c36e433200364ab66d93440eee999125c265"),
    (33, 17, 8): (2044, "cc972fa6d9f53c542411a743873887a3626ec5ff90318be1cdb7d9906f1516d2"),
    (46, 24, 6): (163, "564153efbeb3321b62aa5d2fb6f75c2be77b5ab212dc741ae10c5a1697eec512"),
    (47, 24, 6): (173, "96d467c888ae1f32c35cd2ca26136c082ab96c5e5205a0f03b0bef194b85e21d"),
    (48, 25, 6): (166, "dcb029144f41e37066f70584db1aa4daad24a1da097252acdc083c5b0c8471b5"),
    (49, 25, 6): (172, "8d5d56db90d69adcca292157a79ffb556feafb3f4b595d3a8465b9761829cb3b"),
}


def verify(v, k, t, count, digest):
    name = f"{v}.{k}.{t}.txt"
    raw = (ROOT / name).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"{name}: SHA-256 mismatch. Check the file and LF line endings.")

    # Bit i in incidence[x] records that point x occurs in block i.
    incidence = [0] * (v + 1)
    seen = set()
    for i, line in enumerate(raw.decode("ascii").splitlines()):
        labels = line.split()
        block = frozenset(map(int, labels))
        if len(labels) != k or len(block) != k or min(block) < 1 or max(block) > v:
            raise ValueError(f"{name} line {i + 1}: invalid block")
        if block in seen:
            raise ValueError(f"{name} line {i + 1}: duplicate block")
        seen.add(block)
        for x in block:
            incidence[x] |= 1 << i
    if len(seen) != count:
        raise ValueError(f"{name}: expected {count} blocks, found {len(seen)}")

    # Enumerate strictly increasing tuples. Reuse the intersection for each prefix.
    prefix = []

    def visit(start, remaining, common):
        if remaining == 1:
            for x in range(start, v + 1):
                if not common & incidence[x]:
                    raise ValueError(f"{name}: uncovered subset {prefix + [x]}")
            return v - start + 1
        total = 0
        for x in range(start, v - remaining + 2):
            prefix.append(x)
            total += visit(x + 1, remaining - 1, common & incidence[x])
            prefix.pop()
        return total

    tested = visit(1, t, (1 << count) - 1)
    if tested != comb(v, t):
        raise ValueError(f"{name}: incorrect number of subsets checked")
    print(f"PASS  {name}  {count:,} blocks  {tested:,} subsets  SHA-256 {digest}")
    return tested


def main():
    blocks = subsets = 0
    for parameters, (count, digest) in DESIGNS.items():
        subsets += verify(*parameters, count, digest)
        blocks += count
    print(f"PASS  {len(DESIGNS)} designs  {blocks:,} blocks  {subsets:,} subsets  0 uncovered")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(f"FAIL  {exc}") from exc
