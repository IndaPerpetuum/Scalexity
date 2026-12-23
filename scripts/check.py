"""Independent checks for the article. Uses only Python's standard library."""
import csv
import math
import statistics as st
from pathlib import Path

root = Path(__file__).resolve().parents[1]

def read(name):
    with (root/name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

rows = read("data/Scalexity_Combined_323_09.csv")
assert len(rows) == len({r["id"] for r in rows}) == 323
assert sum(not r["younger_Ma"] for r in rows) == 200
ages = [13.8, 1.9, .563]
eras = ["Molecular", "Cellular", "Multicellular"]
x = list(map(math.log10, ages))
archive = read("data/Fossil_check.csv")
assert len(archive) == 6
removed = {r["id"]:r for r in rows if r["era"] == eras[2] and
           r["younger_Ma"] and float(r["younger_Ma"]) >= 1000}
assert set(removed) == {"R007", "R011", "R023"}
for iteration, sample in enumerate([rows, [r for r in rows if r["id"] not in removed]]):
    medians = [st.median(float(r["length_m"]) for r in sample if r["era"] == e) for e in eras]
    y = list(map(math.log10, medians))
    line = st.linear_regression(x,y)
    slopes = [line.slope] if iteration else [line.slope, -5, -8]
    for m in slopes:
        b = st.mean(y) - m*st.mean(x)
        r2 = 1 - sum((v-m*u-b)**2 for u,v in zip(x,y))/sum((v-st.mean(y))**2 for v in y)
        print(len(sample), "rows", medians, "slope, intercept, R²:", *(round(z,6) for z in [m,b,r2]))
        if m != line.slope:
            continue
        for item in archive[3*iteration:3*iteration+3]:
            fossil = removed[item["id"]]
            age = float(fossil["older_Ma"])/1000
            observed = 1000*float(fossil["length_m"])
            estimate = 1000*10**b*age**m
            expected = dict(zip(eras,medians), slope=m,intercept=b,log_R2=r2,
                            age_Gyr=age,reported_mm=observed,fit_mm=estimate,reported_over_fit=observed/estimate)
            for key,number in expected.items():
                assert math.isclose(number,float(item[key]),rel_tol=1e-10), (item["id"],key)
payne = read("data/payne-2009.csv")
assert {int(r["source_row"]) for r in payne} == set(range(2,95)) and len(payne)==93
assert len({r["midpoint_Ma"] for r in payne})==23
review = [int(r["source_row"]) for r in payne if
          round(math.log10(float(r["volume_mm3"])),2)!=round(float(r["reported_log10_mm3"]),2)]
assert review == [13,16,19,22,25,28,34]
matrix = read("data/Scalexity_12x8_01.csv")
assert len(matrix)==96 and {(int(r["transition"]),r["function_id"]) for r in matrix} == {
    (case, f"F{fn:02d}") for case in range(1,9) for fn in range(1,13)}
keys = {r["key"] for r in read("data/case-references.csv")}
assert all(set(r["case_refs"].split()) <= keys for r in matrix)
print("All checks passed.")
