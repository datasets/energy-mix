"""Build data/energy-mix.csv from OWID's energy dataset in raw/: primary energy by fuel (Energy Institute series),
for every country and region with a fuel breakdown. Run scripts/fetch.sh first."""
import csv, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FUELS = [("coal", "coal"), ("oil", "oil"), ("gas", "gas"), ("nuclear", "nuclear"), ("hydro", "hydro"), ("wind", "wind"),
         ("solar", "solar"), ("biofuels", "biofuel"), ("other_renewables", "other_renewable")]
SHARES = {"coal": "coal", "oil": "oil", "gas": "gas", "nuclear": "nuclear", "hydro": "hydro", "wind": "wind", "solar": "solar",
          "biofuels": "biofuel", "other_renewables": "other_renewables", "fossil": "fossil", "low_carbon": "low_carbon"}

with open(os.path.join(ROOT, "raw", "owid-energy-data.csv"), newline="", encoding="utf-8") as f:
    src = list(csv.DictReader(f))
need = ["country", "year", "iso_code", "primary_energy_consumption"] + [f"{s}_consumption" for _, s in FUELS] + [f"{v}_share_energy" for v in SHARES.values()]
missing = [c for c in need if c not in src[0]]
assert not missing, missing

out = []
for r in src:
    if not r["coal_share_energy"] or not r["primary_energy_consumption"]:
        continue  # keep country-years with the Energy Institute's fuel breakdown
    row = {"country": r["country"], "iso_code": r["iso_code"], "region": "false" if r["iso_code"] and not r["iso_code"].startswith("OWID_") else "true",
           "year": int(r["year"]), "primary_energy_twh": f"{float(r['primary_energy_consumption']):.1f}"}
    for name, s in FUELS:
        v = r[f"{s}_consumption"]
        row[f"{name}_twh"] = f"{float(v):.1f}" if v else ""
    for name, s in SHARES.items():
        v = r[f"{s}_share_energy"]
        row[f"{name}_share"] = f"{float(v):.2f}" if v else ""
    out.append(row)
out.sort(key=lambda x: (x["region"] == "true", x["country"], x["year"]))
keys = [(x["country"], x["year"]) for x in out]
assert len(keys) == len(set(keys))
with open(os.path.join(ROOT, "data", "energy-mix.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(len(out), "rows;", len({x['country'] for x in out}), "countries and regions;", max(x["year"] for x in out))
