#!/bin/sh
# Download Our World in Data's energy dataset (about 9 MB) into raw/ and its codebook into archive/.
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
base=https://raw.githubusercontent.com/owid/energy-data/master
curl -fsSL -A "$ua" "$base/owid-energy-data.csv" -o raw/owid-energy-data.csv
curl -fsSL -A "$ua" "$base/owid-energy-codebook.csv" -o archive/owid-energy-codebook.csv
curl -fsSL -A "$ua" "$base/README.md" -o archive/owid-readme.md
