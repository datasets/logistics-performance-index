Singapore led the World Bank's Logistics Performance Index in 2023 at 4.3 out of 5; Afghanistan and Libya scored 1.9, and high-income countries averaged 3.5 against 2.4 for low-income ones. How easily goods move through each country's ports, customs and transport, scored 1 to 5 for about 160 countries, 2007-2023. From the World Bank.

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Income matters.** In 2023 high-income countries averaged 3.5 out of 5 and low-income countries 2.4.
- **The same countries lead.** Singapore (4.3), Finland (4.2) and Denmark, Germany, the Netherlands and Switzerland (4.1) topped the 2023 index; Germany ranked first in 2010, 2014, 2016 and 2018.
- **China closed the gap with the US and UK.** China scored 3.7 in 2023, level with the UK and just behind the US (3.8); in 2007 it trailed both by half a point or more.

## Data

### data/logistics-performance-index.csv

One row per country and edition (1,079 rows, 171 countries; editions 2007, 2010, 2012, 2014, 2016, 2018 and 2023): name, ISO3 code, World Bank region and income group, overall score and rank, the overall score's confidence bounds (2010-2018), and scores for the six components: customs, infrastructure, international shipments, logistics competence, tracking and tracing, and timeliness.

## Caveats

- **A survey of perceptions.** Scores come from a survey of logistics professionals rating the countries they trade with.
- **2023 is rounded and smaller.** The 2023 edition covers 139 countries and gives scores to one decimal place, so small differences from earlier editions are not meaningful.
- **Today's groupings.** Regions and income groups are the World Bank's current classification, applied to every edition.

## Source and licence

Source: World Bank, Logistics Performance Index, from the Data360 API (dataset WB_LPI, https://data360.worldbank.org/en/dataset/WB_LPI), with names, regions and income groups from the World Bank country API; downloaded 19 December 2026. `archive/SHA256SUMS` records the downloaded files, which `scripts/fetch.py` fetches again.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as for World Bank data. Please credit the World Bank.

## Upkeep

Frozen snapshot. The LPI appears every two to five years; to update, run `scripts/fetch.py` and `scripts/build.py` and update the figures quoted here.
