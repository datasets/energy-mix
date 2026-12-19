#!/bin/sh
# Download Our World in Data's energy dataset (catalog release, about 9 MB) into raw/ and its codebook and readme into archive/.
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
base=https://catalog.ourworldindata.org/energy/owid_energy
curl -fsSL -A "$ua" "$base/owid_energy.csv" -o raw/owid_energy.csv
curl -fsSL -A "$ua" "$base/owid_energy.codebook.csv" -o archive/owid_energy.codebook.csv
curl -fsSL -A "$ua" "$base/readme.md" -o archive/owid_energy-readme.md
