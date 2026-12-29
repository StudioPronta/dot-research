"""Persona-GEO question draw, v1.2. Studio Pronta Lab.

Usage: python3 draw.py YYYY-MM-DD "n1 n2 n3 n4 n5 n6" L
  date      : date of the Swiss Lotto draw used (Europe/Zurich), ISO format
  numbers   : the six main numbers, as published by Swisslos, in any order
  L         : the Lucky Number

Algorithm (language-independent, reproducible by hand with any SHA-256 tool):
  1. Sort the six numbers ascending.
  2. key = "SwissLotto|<date>|<n1-n2-n3-n4-n5-n6>|<L>"   (ASCII, no spaces)
  3. For each frame index i in 1..52, h(i) = SHA-256 of the ASCII string "<key>|<i>",
     read as a 256-bit unsigned integer from its hexadecimal digest.
  4. Rank the 52 indices by h(i) ascending. Rank 1 = smallest h(i).
  5. Selection uses eligibility.csv (frame_index,eligible with eligible = 1 or 0), frozen
     and published before the draw: the 8 highest-ranked eligible records are the study
     questions; the 4 lowest-ranked eligible records are the pilot records.
     Without eligibility.csv the script prints the ranking only.
No pseudo-random generator is used, so the result does not depend on the Python version.
"""
import csv, hashlib, sys, os

date, nums, lucky = sys.argv[1], sys.argv[2], sys.argv[3]
n = sorted(int(x) for x in nums.replace(",", " ").split())
assert len(n) == 6 and len(set(n)) == 6 and all(1 <= x <= 42 for x in n), "six distinct numbers 1-42"
assert 1 <= int(lucky) <= 6, "Lucky Number 1-6"
assert len(date) == 10 and date[4] == "-" and date[7] == "-", "date YYYY-MM-DD"
key = f"SwissLotto|{date}|{'-'.join(map(str, n))}|{int(lucky)}"

here = os.path.dirname(os.path.abspath(__file__))
frame = list(csv.DictReader(open(os.path.join(here, "frame.csv"))))
assert len(frame) == 52
h = {i: hashlib.sha256(f"{key}|{i}".encode("ascii")).hexdigest() for i in range(1, 53)}
order = sorted(range(1, 53), key=lambda i: int(h[i], 16))

print("key:", key)
elig = None
ep = os.path.join(here, "eligibility.csv")
if os.path.exists(ep):
    rows = list(csv.DictReader(open(ep)))
    assert len(rows) == 52 and sorted(int(r["frame_index"]) for r in rows) == list(range(1, 53))
    elig = {int(r["frame_index"]): r["eligible"].strip() == "1" for r in rows}
    ok = [i for i in order if elig[i]]
    assert len(ok) >= 12, "fewer than 12 eligible records"
    study, pilot = set(ok[:8]), set(ok[-4:])
for rank, idx in enumerate(order, 1):
    r = frame[idx - 1]
    tag = ""
    if elig is not None:
        tag = "STUDY" if idx in study else ("PILOT" if idx in pilot else ("eligible" if elig[idx] else "ineligible"))
    print(f"{rank:2d} {tag:10s} frame_index={idx:2d} sa24k_row={r['sa24k_row']} sha256={h[idx]}")
