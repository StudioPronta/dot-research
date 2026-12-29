"""Persona-GEO question draw. Studio Pronta Lab.

Usage: python3 draw.py YYYY-MM-DD "n1 n2 n3 n4 n5 n6" L
  date      : date of the Swiss Lotto draw used (Europe/Zurich)
  numbers   : the six main numbers, as published by Swisslos, in any order
  L         : the Lucky Number

The six numbers are sorted, so the order of publication does not matter.
The seed is SHA-256 of "SwissLotto|<date>|<n1-n2-n3-n4-n5-n6>|<L>".
Python's random.Random(seed) then orders all 52 frame indices.
The first 8 are the primary questions. Indices 9 onwards are replacements,
used strictly in order, only under the eligibility rule in DRAW-PROTOCOL.md.
Anyone can rerun this file and must obtain the same list.
"""
import csv, hashlib, random, sys, os

date, nums, lucky = sys.argv[1], sys.argv[2], sys.argv[3]
n = sorted(int(x) for x in nums.replace(",", " ").split())
assert len(n) == 6 and len(set(n)) == 6 and all(1 <= x <= 42 for x in n), "six distinct numbers 1-42"
assert 1 <= int(lucky) <= 6, "Lucky Number 1-6"
key = f"SwissLotto|{date}|{'-'.join(map(str, n))}|{int(lucky)}"
seed = int(hashlib.sha256(key.encode()).hexdigest(), 16)

here = os.path.dirname(os.path.abspath(__file__))
frame = list(csv.DictReader(open(os.path.join(here, "frame.csv"))))
assert len(frame) == 52
order = list(range(1, 53))
random.Random(seed).shuffle(order)

print("key:", key)
print("seed sha256:", hashlib.sha256(key.encode()).hexdigest())
print("python:", sys.version.split()[0])
for rank, idx in enumerate(order, 1):
    r = frame[idx - 1]
    tag = "PRIMARY" if rank <= 8 else "replacement"
    print(f"{rank:2d} {tag:11s} frame_index={idx:2d} sa24k_row={r['sa24k_row']}")
