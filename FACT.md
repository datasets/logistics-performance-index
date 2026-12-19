# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections, statistics as st
r=list(csv.DictReader(open('data/logistics-performance-index.csv')))
y=[x for x in r if x['year']=='2023']; g=collections.defaultdict(list)
for x in y: g[x['income_group']].append(float(x['lpi_score']))
print({k: round(st.mean(v),2) for k,v in g.items()})
print(sorted((float(x['lpi_score']), x['country']) for x in y)[:3], sorted((float(x['lpi_score']), x['country']) for x in y)[-6:])
print([(x['year'], x['country']) for x in r if x['lpi_rank']=='1'])
for c in ('CHN','USA','GBR'): print(c, [(x['year'], x['lpi_score']) for x in r if x['iso3']==c and x['year'] in ('2007','2023')])
PY
```

Expected: 2023 averages High 3.52, Upper middle 2.80, Lower middle 2.56, Low 2.36. 2023 top Singapore 4.3, Finland 4.2, then Denmark/Germany/Netherlands/Switzerland 4.1; bottom Afghanistan and Libya 1.9. Rank 1: Germany 2010, 2014, 2016, 2018; Singapore 2007, 2012, 2023. China 3.32 (2007) -> 3.7 (2023); US 3.84 -> 3.8; UK 3.99 -> 3.7. Bounds: 80% confidence interval (check LPI report).
