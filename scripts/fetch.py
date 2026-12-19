"""Download the World Bank Logistics Performance Index from the Data360 API into archive/raw/ (not committed).
    python3 scripts/fetch.py        (standard library only)
"""
import json, pathlib, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://data360api.worldbank.org/data360/data?DATABASE_ID=WB_LPI&INDICATOR={}&top=1000&skip={}"
INDICATORS = ["LPI_OVR", "LPI_CTMS", "LPI_INF", "LPI_IS", "LPI_LOG", "LPI_TRC", "LPI_TML"]

out = ROOT / "archive" / "raw"
out.mkdir(parents=True, exist_ok=True)
for ind in INDICATORS:
    rows, skip = [], 0
    while True:
        with urllib.request.urlopen(urllib.request.Request(API.format(ind, skip), headers={"User-Agent": UA}), timeout=120) as r:
            page = json.load(r)
        rows += page["value"]
        skip += 1000
        if skip >= page["count"] or not page["value"]:
            break
        time.sleep(0.5)
    if len(rows) != page["count"]:
        raise SystemExit(f"{ind}: got {len(rows)} of {page['count']}")
    (out / f"{ind}.json").write_text(json.dumps(rows))
    print(ind, len(rows))
