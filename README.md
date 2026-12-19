Where does the world's energy come from, and how fast is it changing? This dataset gives primary energy consumption by fuel (coal, oil, gas, nuclear, hydro, wind, solar, biofuels and other renewables), in terawatt hours and as shares of the total, for the world, about 80 countries and many regions every year since 1965, from the Energy Institute's Statistical Review of World Energy as published by Our World in Data.

## What stands out

- **Fossil fuels still supply four-fifths of the world's energy.** Coal, oil and gas supplied 81% of primary energy in 2024, down from 94% in 1965, while the world used four times as much energy.
- **Coal's share has not fallen this century.** It supplied 26% of world energy in 2024, about the same as in 2000 (25%): coal still supplies more than half of China's and India's energy.
- **Wind and solar are growing from a small base.** Together they supplied about 6% of world primary energy in 2024; all low-carbon sources, including nuclear and hydro, about 19%.
- **The Nordic countries lead.** Low-carbon sources supply about 80% of Iceland's energy and more than 70% of Sweden's and Norway's.

## Data

- `data/energy-mix.csv`: one row per country or region and year: total primary energy and energy from each fuel in terawatt hours, each fuel's share, and the shares of fossil and low-carbon energy.

Countries are flagged `region: false`; regions, income groups and the historical USSR are flagged `true`. Regions ending in "(EI)" are the Energy Institute's own groupings; the others are Our World in Data's.

## Method and caveats

Primary energy counts electricity from nuclear, hydro, wind and solar by the fossil fuel that would be needed to generate it (the "substitution method"), as the Energy Institute does, so their shares are higher than in statistics that count only the electricity produced. The Energy Institute covers about 80 countries individually and groups the rest; only country-years with its breakdown by fuel are included. Traditional biomass such as wood and dung is not included, which understates energy use in many poorer countries. Our World in Data's total for some countries draws on the US Energy Information Administration as well.

## Source and licence

Energy Institute, [Statistical Review of World Energy](https://www.energyinst.org/statistical-review/) (2025 edition, data to 2024), as published in [Our World in Data's energy dataset](https://github.com/owid/energy-data), retrieved 19 December 2026; OWID's codebook and README are in `archive/`. Our World in Data's dataset is licensed CC BY 4.0; it notes that third-party data keep their own terms, and the Energy Institute's data are redistributed with attribution. Credit: Energy Institute, Statistical Review of World Energy (2025); Our World in Data.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) downloads the OWID file every Monday (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check. New data arrive once a year, after each edition of the Statistical Review (usually June); the figures above are for 2024.
