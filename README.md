Where does the world's energy come from, and how fast is it changing? This dataset gives total energy supply by fuel (coal, oil, gas, nuclear, hydro, wind, solar, biofuels and other renewables), in terawatt hours and as shares of the total, for the world, about 80 countries and many regions every year since 1965, from the Energy Institute's Statistical Review of World Energy as published by Our World in Data.

## What stands out

- **Fossil fuels still supply 86% of the world's energy.** Coal, oil and gas supplied 86% of total energy supply in 2025, down from 97% in 1965, while the world used four times as much energy.
- **Coal is holding on.** It supplied 28% of world energy in 2025, down from 39% in 1965 but up from 26% in 2000, after climbing back to about 31% in 2011-13; it still supplies more than half of China's and India's energy.
- **Wind and solar are growing from a small base.** Together they supplied about 3% of world energy in 2025; all low-carbon sources, including nuclear and hydro, about 14%.
- **A few countries lead.** Low-carbon sources supply about 85% of Iceland's energy, more than 60% of Sweden's and more than half of Finland's, France's, Norway's and New Zealand's.

## Data

- `data/energy-mix.csv`: one row per country or region and year: total energy supply and supply from each fuel in terawatt hours, each fuel's share, and the shares of fossil and low-carbon energy.

Countries are flagged `region: false`; regions, income groups and the historical USSR are flagged `true`. Regions ending in "(EI)" are the Energy Institute's own groupings; the others are Our World in Data's. The USSR appears until 1984 and its successor states from 1985, so adding up countries before 1985 leaves them out.

## Method and caveats

Since its 2025 edition the Energy Institute measures total energy supply, counting electricity from hydro, wind and solar at its output and nuclear by the heat its reactors produce; earlier editions, and many older charts, used the "substitution method", which counts hydro, wind and solar electricity as the fossil fuel needed to generate it and so gives them larger shares (wind and solar more than twice as large). Shares here are not comparable with those older figures, nor with shares of electricity generation. The Energy Institute covers about 80 countries individually and groups the rest; only country-years with its breakdown by fuel are included. Traditional biomass such as wood and dung is not included, which understates energy use in many poorer countries.

## Source and licence

Energy Institute, [Statistical Review of World Energy](https://www.energyinst.org/statistical-review/) (2026 edition, data to 2025), as published in [Our World in Data's energy dataset](https://catalog.ourworldindata.org/energy/owid_energy/readme.md), retrieved 19 December 2026; OWID's codebook and readme are in `archive/`. Our World in Data's own work is licensed CC BY 4.0; OWID notes that third-party data keep their own terms, and it publishes the Energy Institute's series with credit to the Energy Institute. Credit: Energy Institute, Statistical Review of World Energy (2026); Our World in Data.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) downloads the OWID file every Monday (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check. New data arrive once a year, after each edition of the Statistical Review (usually June); the figures above are for 2025.
