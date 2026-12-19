"""Build data/energy-mix.csv from OWID's energy dataset in raw/: total energy supply by fuel (Energy Institute
series, which start in 1965), for every country and region with a fuel breakdown. Run scripts/fetch.sh first."""
import csv, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FUELS = [("coal", "coal"), ("oil", "oil"), ("gas", "gas"), ("nuclear", "nuclear"), ("hydro", "hydro"), ("wind", "wind"), ("solar", "solar"),
         ("biofuels", "biofuels"), ("other_renewables", "other_renewables_including_bioenergy")]
GROUPS = [("fossil", "fossil_fuels"), ("low_carbon", "low_carbon")]

with open(os.path.join(ROOT, "raw", "owid_energy.csv"), newline="", encoding="utf-8") as f:
    src = list(csv.DictReader(f))
need = ["country", "year", "iso_code", "total_energy_twh"] + [f"{s}_energy_twh" for _, s in FUELS] + [f"{s}_energy_share_pct" for _, s in FUELS + GROUPS]
missing = [c for c in need if c not in src[0]]
assert not missing, missing

num = lambda v: float(v) if v else None
out = []
for r in src:
    y = int(r["year"])
    total = num(r["total_energy_twh"])
    if y < 1965 or not total or not r["coal_energy_share_pct"]:
        continue  # the Energy Institute's breakdown by fuel starts in 1965; earlier world figures come from other sources
    row = {"country": r["country"], "iso_code": r["iso_code"], "region": "false" if r["iso_code"] and not r["iso_code"].startswith("OWID_") else "true",
           "year": y, "total_energy_twh": f"{total:.1f}"}
    for name, s in FUELS:
        v = num(r[f"{s}_energy_twh"])
        row[f"{name}_twh"] = "" if v is None else f"{v:.1f}"
    for name, s in FUELS + GROUPS:
        v = num(r[f"{s}_energy_share_pct"])
        row[f"{name}_share"] = "" if v is None else f"{v:.2f}"
    out.append(row)
out.sort(key=lambda x: (x["region"] == "true", x["country"], x["year"]))
keys = [(x["country"], x["year"]) for x in out]
assert len(keys) == len(set(keys))
with open(os.path.join(ROOT, "data", "energy-mix.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(len(out), "rows;", len({x['country'] for x in out}), "countries and regions;", max(x["year"] for x in out))
