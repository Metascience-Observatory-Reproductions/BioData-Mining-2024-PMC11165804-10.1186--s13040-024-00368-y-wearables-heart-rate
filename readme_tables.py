"""Print the README's "Published vs generated values" table from vital_signs_supplement.csv and the
generator (rows 1, 2 and 30 of every file; '*' marks a cell that does not reproduce).

Run:  python readme_tables.py
"""
import csv
from pathlib import Path

import numpy as np

from replay import RECIPES, N

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "vital_signs_supplement.csv")))
u = np.random.RandomState(5489).random_sample(N * len(RECIPES))
SHOW = [1, 2, 30]
print("<table>")
print('<tr><th rowspan="2">file (.txt)</th><th rowspan="2">stream positions</th>'
      + "".join(f'<th colspan="2">row {r}</th>' for r in SHOW) + "</tr>")
print("<tr>" + "<th>published</th><th>generated</th>" * len(SHOW) + "</tr>")
for k, (name, (a, b, dec)) in enumerate(RECIPES.items()):
    cells = []
    for r in SHOW:
        pub = rows[r - 1][name]
        g = f"{round(a + b * u[N * k + r - 1], dec):.{dec}f}"
        star = "" if float(pub) == float(g) else "*"
        cells.append(f"<td>{pub}{star}</td><td>{g}</td>")
    print(f"<tr><td>{name}</td><td>{N * k}-{N * k + N - 1}</td>" + "".join(cells) + "</tr>")
print("</table>")
