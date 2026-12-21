"""Replay Supplementary Material 1 of Del-Valle-Soto et al., BioData Mining 17, 15 (2024), from
MATLAB's default random stream (Mersenne Twister, seed 5489), using NumPy only.

MATLAB's `rand` after `rng('default')` gives the same doubles as NumPy's legacy
`RandomState(5489).random_sample()`; that stream has not changed between NumPy versions.

The supplement (13040_2024_368_MOESM1_ESM.zip) holds 48 files of 30 values: six vital signs for
each of eight behavior change techniques. File k, in the order below (technique by technique, and
within each technique HR, BF, T, REMS, DS, OS), is stream positions 30*k to 30*k + 29, mapped as
round(a + b * u): an integer, temperature to 1 decimal. A published cell is "reproduced" when it
equals the generated value rounded as printed. Cells that do not reproduce are written to
not_reproduced.csv; their number per file is fixed below, so the script fails if any other cell
stops matching.

Run:  python replay.py     (writes compare.csv and not_reproduced.csv; exit status 0 on success)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 30

# file: (a, b, decimals printed); file k in this order uses stream positions 30*k .. 30*k + 29
RECIPES = {
    "HR_Induction": (63, 32, 0),                     "BF_Induction": (13, 5, 0),
    "T_Induction": (36.6, 0.7, 1),                   "REMS_Induction": (20, 5, 0),
    "DS_Induction": (10, 10, 0),                     "OS_Induction": (95, 4, 0),
    "HR_Self-appraisal": (63, 30, 0),                "BF_Self-appraisal": (12, 6, 0),
    "T_Self-appraisal": (36.5, 0.8, 1),              "REMS_Self-appraisal": (20, 5, 0),
    "DS_Self-appraisal": (10, 10, 0),                "OS_Self-appraisal": (95, 4, 0),
    "HR_Goal-setting": (63, 29, 0),                  "BF_Goal-setting": (12, 6, 0),
    "T_Goal-setting": (36.5, 0.8, 1),                "REMS_Goal-setting": (20, 5, 0),
    "DS_Goal-setting": (10, 10, 0),                  "OS_Goal-setting": (95, 4, 0),
    "HR_Gamification": (72, 26, 0),                  "BF_Gamification": (14, 4, 0),
    "T_Gamification": (36.8, 0.5, 1),                "REMS_Gamification": (18, 7, 0),
    "DS_Gamification": (8, 11, 0),                   "OS_Gamification": (93, 6, 0),
    "HR_Personalization": (64, 33, 0),               "BF_Personalization": (13, 6, 0),
    "T_Personalization": (36.6, 0.8, 1),             "REMS_Personalization": (19, 7, 0),
    "DS_Personalization": (10, 8, 0),                "OS_Personalization": (93, 6, 0),
    "HR_Behavior-self-monitoring": (66, 33, 0),      "BF_Behavior-self-monitoring": (14, 6, 0),
    "T_Behavior-self-monitoring": (36.7, 0.8, 1),    "REMS_Behavior-self-monitoring": (16, 6, 0),
    "DS_Behavior-self-monitoring": (8, 12, 0),       "OS_Behavior-self-monitoring": (94, 3, 0),
    "HR_Social-support": (70, 30, 0),                "BF_Social-support": (13, 7, 0),
    "T_Social-support": (36.6, 0.9, 1),              "REMS_Social-support": (15, 6, 0),
    "DS_Social-support": (7, 9, 0),                  "OS_Social-support": (92, 4, 0),
    "HR_Provision-of-instructions": (63, 27, 0),     "BF_Provision-of-instructions": (12, 6, 0),
    "T_Provision-of-instructions": (36.5, 0.7, 1),   "REMS_Provision-of-instructions": (21, 4, 0),
    "DS_Provision-of-instructions": (12, 8, 0),      "OS_Provision-of-instructions": (96, 3, 0),
}

# Number of cells per file that differ from the generated value (README, "Not explained"),
# in the same order as RECIPES.
EXPECTED_NOT_REPRODUCED = [2, 5, 2, 3, 5, 4,   0, 3, 0, 0, 6, 0,   2, 3, 4, 0, 7, 0,
                           2, 4, 2, 3, 5, 2,   0, 4, 0, 0, 6, 0,   2, 2, 2, 2, 3, 3,
                           2, 7, 0, 0, 3, 1,   0, 4, 0, 2, 3, 3]


def main():
    # --- the stream: one MATLAB session after rng('default') --------------------------------
    u = np.random.RandomState(5489).random_sample(N * len(RECIPES))   # MATLAB: rng('default'); u = rand(1440, 1)

    rows = list(csv.DictReader(open(HERE / "vital_signs_supplement.csv")))
    compare, missing = [], []
    failed = False
    print(f"{'file':31s} {'stream':>9s}  {'recipe':24s} reproduced")
    for k, (name, (a, b, dec)) in enumerate(RECIPES.items()):
        start = N * k
        gen = a + b * u[start:start + N]
        ok_count = 0
        for i, r in enumerate(rows):
            text = r[name]
            pub, g = float(text), float(gen[i])
            as_printed = round(g, dec)
            rec = {"file": name, "row": i + 1, "stream_position": start + i, "published": text,
                   "generated": repr(g), "diff": "0" if pub == g else f"{pub - g:.2e}"}
            if pub == as_printed:
                ok_count += 1
                compare.append(rec)
            else:
                rec["generated_as_printed"] = f"{as_printed:.{dec}f}"
                missing.append(rec)
        if N - ok_count != EXPECTED_NOT_REPRODUCED[k]:
            failed = True
        form = f"round({a:g} + {b:g} * u{', 1' if dec else ''})"
        print(f"{name:31s} {start:4d}-{start + N - 1:<4d}  {form:24s} {ok_count:2d} of {N}")

    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["file", "row", "stream_position", "published", "generated", "diff"])
        w.writeheader()
        w.writerows(compare)
    with open(HERE / "not_reproduced.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["file", "row", "stream_position", "published", "generated_as_printed",
                               "generated", "diff"])
        w.writeheader()
        w.writerows(missing)

    n_all = N * len(RECIPES)
    n_expected = sum(EXPECTED_NOT_REPRODUCED)
    print(f"\n{len(missing)} of {n_all} published values differ from the generated value "
          f"(listed in not_reproduced.csv; expected {n_expected}).")
    print(f"{len(compare)} of {n_all - n_expected} claimed values reproduced "
          f"({n_all} values in 48 files examined).")
    sys.exit(1 if failed or len(compare) != n_all - n_expected else 0)


if __name__ == "__main__":
    main()
