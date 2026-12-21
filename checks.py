"""Consistency checks for the supplementary data of Del-Valle-Soto et al., BioData Mining 17, 15
(2024). Reads vital_signs_supplement.csv (the 48 supplementary files) and recomputes the paper's
statistics (Tables 5-8) from them. Tables are transcribed below from the article. Uses NumPy and
SciPy; the generator is only used to compare the published files with the generated values.

Run:  python checks.py
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

from replay import RECIPES, N   # the recipes only

HERE = Path(__file__).resolve().parent
TECH = ["Induction", "Self-appraisal", "Goal-setting", "Gamification", "Personalization",
        "Behavior-self-monitoring", "Social-support", "Provision-of-instructions"]
VITALS = ["HR", "BF", "T", "REMS", "DS", "OS"]
rows = list(csv.DictReader(open(HERE / "vital_signs_supplement.csv")))
PUB = {n: np.array([float(r[n]) for r in rows]) for n in RECIPES}
U = np.random.RandomState(5489).random_sample(20000)   # MATLAB rng('default'); rand
GEN = {}
for k, (n, (a, b, dec)) in enumerate(RECIPES.items()):
    GEN[n] = np.round(a + b * U[N * k:N * k + N], dec)

def ok_mask(n):
    return np.abs(PUB[n] - GEN[n]) < 1e-9

# ---- Table 5: Shapiro-Wilk "Sig." per file (transcribed) ----
TABLE5 = {
    "BF_Behavior-self-monitoring": 0.042, "BF_Gamification": 0.187, "BF_Goal-setting": 0.332,
    "BF_Induction": 0.222, "BF_Personalization": 0.166, "BF_Provision-of-instructions": 0.208,
    "BF_Self-appraisal": 0.043, "BF_Social-support": 0.022,
    "DS_Behavior-self-monitoring": 0.181, "DS_Gamification": 0.008, "DS_Goal-setting": 0.735,
    "DS_Induction": 0.071, "DS_Personalization": 0.214, "DS_Provision-of-instructions": 0.024,
    "DS_Self-appraisal": 0.030, "DS_Social-support": 0.033,
    "HR_Behavior-self-monitoring": 0.493, "HR_Gamification": 0.148, "HR_Goal-setting": 0.562,
    "HR_Induction": 0.035, "HR_Personalization": 0.007, "HR_Provision-of-instructions": 0.185,
    "HR_Self-appraisal": 0.706, "HR_Social-support": 0.292,
    "OS_Behavior-self-monitoring": 0.001, "OS_Gamification": 0.271, "OS_Goal-setting": 0.012,
    "OS_Induction": 0.003, "OS_Personalization": 0.002, "OS_Provision-of-instructions": 0.000,
    "OS_Self-appraisal": 0.004, "OS_Social-support": 0.019,
    "REMS_Behavior-self-monitoring": 0.028, "REMS_Gamification": 0.007, "REMS_Goal-setting": 0.063,
    "REMS_Induction": 0.189, "REMS_Personalization": 0.016, "REMS_Provision-of-instructions": 0.042,
    "REMS_Self-appraisal": 0.044, "REMS_Social-support": 0.047,
    "T_Behavior-self-monitoring": 0.001, "T_Gamification": 0.002, "T_Goal-setting": 0.001,
    "T_Induction": 0.000, "T_Personalization": 0.007, "T_Provision-of-instructions": 0.016,
    "T_Self-appraisal": 0.294, "T_Social-support": 0.133,
}
# ---- Table 6: Friedman chi-square per vital sign (N = 30, D.F. = 7, P-value 0.000) ----
TABLE6 = {"BF": 26.883, "DS": 43.474, "HR": 34.538, "OS": 70.931, "REMS": 99.556, "T": 41.109}
# ---- Table 8: Friedman mean ranks, columns BF DS HR OS REMS T ----
TABLE8 = {
    "Goal-setting":              [3.68, 5.87, 3.42, 5.85, 5.32, 3.48],
    "Provision-of-instructions": [4.5, 5.7, 3.95, 5.83, 6.15, 3.17],
    "Self-appraisal":            [3.28, 5.12, 4.02, 5.77, 6.12, 3.65],
    "Induction":                 [3.78, 5.22, 5.13, 5.4, 5.13, 4.13],
    "Personalization":           [5.23, 3.68, 3.35, 3.62, 5.2, 4.58],
    "Behavior-self-monitoring":  [5.5, 3.85, 4.53, 3.62, 2.67, 5.43],
    "Gamification":              [5.45, 3.62, 5.67, 3.65, 3.78, 6.0],
    "Social-support":            [4.57, 2.95, 5.93, 2.27, 1.63, 5.55],
}
T8COLS = ["BF", "DS", "HR", "OS", "REMS", "T"]
# ---- Table 7: vital signs with significant post-hoc Wilcoxon tests (row, column); a trailing
# "_" marks an underlined sign ("the BCT from the row is higher than the BCT from the column") ----
TABLE7 = {
    ("Behavior-self-monitoring", "Gamification"): "HR REMS",
    ("Behavior-self-monitoring", "Goal-setting"): "BF_ DS OS REMS T_",
    ("Behavior-self-monitoring", "Induction"): "BF_ OS REMS",
    ("Behavior-self-monitoring", "Personalization"): "HR_ REMS",
    ("Behavior-self-monitoring", "Provision-of-instructions"): "DS OS REMS T_",
    ("Behavior-self-monitoring", "Self-appraisal"): "BF_ OS REMS T_",
    ("Behavior-self-monitoring", "Social-support"): "HR OS_",
    ("Gamification", "Goal-setting"): "BF_ DS HR_ OS REMS T_",
    ("Gamification", "Induction"): "BF_ DS OS REMS T_",
    ("Gamification", "Personalization"): "HR_ REMS T_",
    ("Gamification", "Provision-of-instructions"): "DS HR_ OS REMS T_",
    ("Gamification", "Self-appraisal"): "BF_ DS HR_ OS REMS T_",
    ("Gamification", "Social-support"): "OS_ REMS_",
    ("Goal-setting", "Induction"): "HR",
    ("Goal-setting", "Personalization"): "BF DS_ OS_ T",
    ("Goal-setting", "Provision-of-instructions"): "",
    ("Goal-setting", "Self-appraisal"): "",
    ("Goal-setting", "Social-support"): "DS_ HR OS_ REMS_ T",
    ("Induction", "Personalization"): "BF HR_ OS_",
    ("Induction", "Provision-of-instructions"): "HR_",
    ("Induction", "Self-appraisal"): "REMS",
    ("Induction", "Social-support"): "DS_ OS_ REMS_ T",
    ("Personalization", "Provision-of-instructions"): "DS OS",
    ("Personalization", "Self-appraisal"): "BF_ DS OS",
    ("Personalization", "Social-support"): "HR OS_ REMS_ T",
    ("Provision-of-instructions", "Self-appraisal"): "BF_",
    ("Provision-of-instructions", "Social-support"): "DS_ HR OS_ REMS_ T",
    ("Self-appraisal", "Social-support"): "DS_ HR OS_ REMS_ T",
}
# ---- Table 4: "Typical values" ----
TABLE4 = {"HR": (60, 100), "BF": (12, 18), "T": (36.5, 37.3), "OS": (95, 100), "REMS": (20, 25),
          "DS": (10, 20)}

def matrix(vital, src):
    return np.column_stack([src[f"{vital}_{t}"] for t in TECH])

print("1. Stream layout. The 48 files are 30 consecutive draws each of one stream, at positions "
      "30*k, technique by technique (Induction, Self-appraisal, Goal-setting, Gamification, "
      "Personalization, Behavior-self-monitoring, Social-support, Provision-of-instructions) and "
      "within each technique HR, BF, T, REMS, DS, OS.")
win = np.lib.stride_tricks.sliding_window_view(U, N)
best_other = []
for k, (n, (a, b, dec)) in enumerate(RECIPES.items()):
    counts = (np.abs(np.round(a + b * win, dec) - PUB[n]) < 1e-9).sum(1)
    own = counts[N * k]
    counts[N * k] = -1
    best_other.append(counts.max())
print(f"   With each file's own recipe, its position reproduces {min(ok_mask(n).sum() for n in RECIPES)}-"
      f"{max(ok_mask(n).sum() for n in RECIPES)} of 30 values; the best other position among the "
      f"first {len(win)} reproduces at most {max(best_other)} (median {int(np.median(best_other))}).")

print("2. Constants. Each file's a and b (integers; tenths for temperature) against every other pair "
      "on the same grid, at the same stream position:")
gaps = []
for k, (n, (a0, b0, dec)) in enumerate(RECIPES.items()):
    s = 10.0 ** -dec
    u = U[N * k:N * k + N]
    y = PUB[n]
    best = 0
    for a in np.arange(np.min(y) - 10 * s, np.max(y) + s / 2, s):
        for b in np.arange(s, np.ptp(y) + 10 * s, s):
            if abs(a - a0) < s / 2 and abs(b - b0) < s / 2:
                continue
            best = max(best, int((np.abs(np.round(a + b * u, dec) - y) < 1e-9).sum()))
    gaps.append((int(ok_mask(n).sum()), best))
print(f"   chosen constants reproduce {min(g[0] for g in gaps)}-{max(g[0] for g in gaps)} values per file; "
      f"the best other pair reproduces {min(g[1] for g in gaps)}-{max(g[1] for g in gaps)}; in every "
      f"file the chosen pair is ahead by at least {min(g[0] - g[1] for g in gaps)}.")

margin = []
for k, (n, (a, b, dec)) in enumerate(RECIPES.items()):
    x = (a + b * U[N * k:N * k + N]) * 10 ** dec
    margin.append(np.min(np.abs(x - np.floor(x) - 0.5)))
print(f"3. Rounding. The closest any of the 1,440 generated values comes to a rounding boundary is "
      f"{min(margin):.1e} of the last printed unit, so MATLAB's and NumPy's round give the same values.")

print("4. Cells that do not reproduce:")
miss = [(n, i) for n in RECIPES for i in np.where(~ok_mask(n))[0]]
outside = sum(1 for n, i in miss
              if not (round(RECIPES[n][0], 1) <= PUB[n][i] <= round(RECIPES[n][0] + RECIPES[n][1], 1)))
higher = sum(1 for n, i in miss if PUB[n][i] > GEN[n][i])
by_vital = {v: sum(1 for n, _ in miss if n.split("_")[0] == v) for v in VITALS}
by_tech = {t: sum(1 for n, _ in miss if n.split("_", 1)[1] == t) for t in TECH}
print(f"   {len(miss)} cells; {outside} lie outside their file's recipe range [a, a + b]; "
      f"{higher} are higher than the generated value and {len(miss) - higher} lower.")
print(f"   by vital sign: {by_vital}")
print(f"   by technique: {by_tech}")
diffs = np.array([PUB[n][i] - GEN[n][i] for n, i in miss if not n.startswith("T_")])
print(f"   integer files: |published - generated| from {np.abs(diffs).min():g} to {np.abs(diffs).max():g}, "
      f"median {np.median(np.abs(diffs)):g}.")

print("5. Table 4 ('Typical values') and the recipe ranges:")
inside = [n for n, (a, b, d) in RECIPES.items()
          if TABLE4[n.split("_")[0]][0] <= a and a + b <= TABLE4[n.split("_")[0]][1]]
print(f"   {len(inside)} of 48 recipe ranges [a, a + b] lie inside Table 4's typical range of their vital sign.")
exact = [n for n, (a, b, d) in RECIPES.items() if (a, round(a + b, 1)) == TABLE4[n.split("_")[0]]]
print(f"   {len(exact)} recipe ranges equal Table 4's range exactly: {', '.join(exact)}.")
out_pub = [(n, i) for n in RECIPES for i in range(N)
           if not (TABLE4[n.split("_")[0]][0] <= PUB[n][i] <= TABLE4[n.split("_")[0]][1])]
out_miss = sum(1 for x in out_pub if not ok_mask(x[0])[x[1]])
print(f"   {len(out_pub)} published cells lie outside Table 4's typical range; {out_miss} of them are "
      f"cells that do not reproduce.")

print("6. Table 5 (Shapiro-Wilk 'Sig.', 3 decimals), recomputed from each published file:")
eq5 = [n for n in RECIPES if round(stats.shapiro(PUB[n]).pvalue, 3) == TABLE5[n]]
print(f"   {len(eq5)} of {len(TABLE5)} equal the table.")
for n in RECIPES:
    if n not in eq5:
        print(f"   differs: {n}: table {TABLE5[n]}, file {stats.shapiro(PUB[n]).pvalue:.3f}")

print("7. Table 6 (Friedman test per vital sign, 30 participants x 8 techniques, rows paired by line "
      "number):")
eq6 = 0
for v in VITALS:
    fr = stats.friedmanchisquare(*matrix(v, PUB).T)
    eq6 += round(fr.statistic, 3) == TABLE6[v]
    print(f"   {v:4s} chi-square {fr.statistic:.3f} (table {TABLE6[v]}), p = {fr.pvalue:.1e}")
print(f"   {eq6} of 6 chi-square values equal the table.")

print("8. Table 8 (Friedman mean ranks):")
eq8 = tot8 = 0
for t, vals in TABLE8.items():
    for v, x in zip(T8COLS, vals):
        r = stats.rankdata(matrix(v, PUB), axis=1).mean(0)[TECH.index(t)]
        tot8 += 1
        eq8 += round(r, 2) == x
print(f"   {eq8} of {tot8} mean ranks equal the table.")

print("9. Table 7 (post-hoc Wilcoxon signed-rank tests, normal approximation with tie correction, "
      "no continuity correction, p < 0.05):")
agree = 0
dir_ok = dir_n = 0
for (r, c), text in TABLE7.items():
    pub_set = {s.rstrip("_") for s in text.split()}
    under = {s.rstrip("_") for s in text.split() if s.endswith("_")}
    sig = set()
    for v in VITALS:
        x, y = PUB[f"{v}_{r}"], PUB[f"{v}_{c}"]
        if stats.wilcoxon(x, y, zero_method="wilcox", correction=False, method="approx").pvalue < 0.05:
            sig.add(v)
            d = x - y
            d = d[d != 0]
            rk = stats.rankdata(np.abs(d))
            row_higher = rk[d > 0].sum() > rk[d < 0].sum()
            if v in pub_set:
                dir_n += 1
                dir_ok += row_higher == (v in under)
    agree += sig == pub_set
    if sig != pub_set:
        print(f"   differs: {r} vs {c}: table {sorted(pub_set)}, files {sorted(sig)}")
print(f"   {agree} of {len(TABLE7)} technique pairs list exactly the vital signs significant in the "
      f"files. Underlining agrees with the direction (row higher) for {dir_ok} of {dir_n} listed signs.")

print("10. The same statistics from the generated values (every cell as generated, i.e. with the "
      f"{len(miss)} cells that do not reproduce replaced by their generated value):")
for v in VITALS:
    fp = stats.friedmanchisquare(*matrix(v, PUB).T)
    fg = stats.friedmanchisquare(*matrix(v, GEN).T)
    print(f"   {v:4s} Friedman chi-square: published files {fp.statistic:7.3f} (p = {fp.pvalue:.1e}); "
          f"generated {fg.statistic:7.3f} (p = {fg.pvalue:.1e})")
sw_pub = sum(stats.shapiro(PUB[n]).pvalue < 0.05 for n in RECIPES)
sw_gen = sum(stats.shapiro(GEN[n]).pvalue < 0.05 for n in RECIPES)
print(f"   Shapiro-Wilk p < 0.05: {sw_pub} of 48 published files, {sw_gen} of 48 generated files.")

print("11. Size. Every file holds 30 values: the Methodology describes '30 randomly selected "
      "individuals' exposed to 8 techniques, one week each.")
