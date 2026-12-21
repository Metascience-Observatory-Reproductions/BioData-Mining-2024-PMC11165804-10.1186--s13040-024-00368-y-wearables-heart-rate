"""Transcribe Supplementary Material 1 (13040_2024_368_MOESM1_ESM.zip) into vital_signs_supplement.csv.

The archive holds a folder Data/ with 48 text files named <vital sign>_<technique>.txt. Each file
is a title line (e.g. "Heart rate (HR)"), a blank line, then 30 values, one per line. The CSV has
one row per line position (1-30) and one column per file (the file name without .txt), in the
order the values sit in the random stream (see replay.py). Values are copied as printed.

Run:  python transcribe_supplement.py   (reads sources/13040_2024_368_MOESM1_ESM.zip)
"""
import csv
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TECHNIQUES = ["Induction", "Self-appraisal", "Goal-setting", "Gamification", "Personalization",
              "Behavior-self-monitoring", "Social-support", "Provision-of-instructions"]
VITALS = ["HR", "BF", "T", "REMS", "DS", "OS"]
NAMES = [f"{v}_{t}" for t in TECHNIQUES for v in VITALS]

z = zipfile.ZipFile(HERE / "sources" / "13040_2024_368_MOESM1_ESM.zip")
assert sorted(n for n in z.namelist() if n.endswith(".txt")) == sorted(f"Data/{n}.txt" for n in NAMES)
cols, titles = {}, {}
for n in NAMES:
    lines = z.read(f"Data/{n}.txt").decode("ascii").split("\n")
    titles[n] = lines[0].strip()
    assert lines[1].strip() == ""
    vals = [s.strip() for s in lines[2:] if s.strip()]
    assert len(vals) == 30, n
    cols[n] = vals
with open(HERE / "vital_signs_supplement.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["row"] + NAMES)
    for i in range(30):
        w.writerow([i + 1] + [cols[n][i] for n in NAMES])
print("title lines:", sorted(set(titles.values())))
print(f"wrote vital_signs_supplement.csv: 30 rows x {len(NAMES)} files")
