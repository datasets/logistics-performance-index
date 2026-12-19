"""Build data/logistics-performance-index.csv from the World Bank Data360 downloads in archive/raw/.
    python3 scripts/build.py        (standard library only; run scripts/fetch.py first)

Reads LPI_OVR.json, which holds the overall score and, as COMP_BREAKDOWN_1 values, the six component
scores; COMP_BREAKDOWN_2 tells score (WB_LPI_SC), rank (WB_LPI_RK) and the score's lower and upper
bounds (WB_LPI_SC_LB, WB_LPI_SC_UB). Country names, regions and income groups come from the World Bank
country API (wb-countries.json); a few economies missing there are named from NAMES.
One row per country and edition. Stops on a repeated observation or an unknown country code.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
COMPONENTS = {"WB_LPI_CTMS": "customs", "WB_LPI_INF": "infrastructure", "WB_LPI_IS": "international_shipments",
              "WB_LPI_LOG": "logistics_competence", "WB_LPI_TRC": "tracking_tracing", "WB_LPI_TML": "timeliness"}
OVERALL = {"WB_LPI_SC": "lpi_score", "WB_LPI_RK": "lpi_rank", "WB_LPI_SC_LB": "lpi_score_lower", "WB_LPI_SC_UB": "lpi_score_upper"}
NAMES = {"TWN": ("Taiwan, China", "East Asia & Pacific", "High income"),
         "YUG": ("Serbia and Montenegro", "Europe & Central Asia", "")}  # 2007 edition only; no income group today
FIELDS = ["year", "iso3", "country", "region", "income_group", *OVERALL.values(), *COMPONENTS.values()]


def fail(msg):
    raise SystemExit(f"build: {msg}")


meta = {c["id"]: (c["name"], c["region"]["value"].strip(), c["incomeLevel"]["value"].strip()) for c in json.loads((RAW / "wb-countries.json").read_text())[1]}
meta.update(NAMES)
rows = {}
seen = set()
for o in json.loads((RAW / "LPI_OVR.json").read_text()):
    b1, b2 = o["COMP_BREAKDOWN_1"], o["COMP_BREAKDOWN_2"]
    if b1 == "_T" and b2 in OVERALL:
        col = OVERALL[b2]
    elif b1 in COMPONENTS and b2 == "WB_LPI_SC":
        col = COMPONENTS[b1]
    else:
        continue
    key = (o["REF_AREA"], o["TIME_PERIOD"], col)
    if key in seen:
        fail(f"repeated {key}")
    seen.add(key)
    iso = o["REF_AREA"]
    if iso not in meta:
        fail(f"unknown country code {iso}")
    row = rows.setdefault((iso, o["TIME_PERIOD"]), {"year": o["TIME_PERIOD"], "iso3": iso, "country": meta[iso][0], "region": meta[iso][1], "income_group": meta[iso][2]})
    v = float(o["OBS_VALUE"])
    row[col] = str(int(v)) if col == "lpi_rank" else f"{v:.4f}".rstrip("0").rstrip(".")
out = sorted(rows.values(), key=lambda r: (r["year"], r["country"]))
missing = [r for r in out if "lpi_score" not in r]
if missing:
    fail(f"{len(missing)} rows without an overall score, e.g. {missing[0]}")
with open(ROOT / "data" / "logistics-performance-index.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(out)
print(f"data/logistics-performance-index.csv: {len(out)} rows, {len({r['iso3'] for r in out})} countries")
