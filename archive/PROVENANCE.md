# Provenance

Retrieved 2026-12-12 from https://download.geonames.org/export/dump/ (no key): `countryInfo.txt`, `admin1CodesASCII.txt`, `timeZones.txt` and `readme.txt` (licence), stored unchanged; sizes and SHA-256 in `sources.json`.

`scripts/build.py` reads the tab-separated files (UTF-8; comment lines starting with `#` skipped; the first line of `timeZones.txt` is a header), strips stray spaces, adds neighbour names and counts and a `current` flag (false for CS Serbia and Montenegro and AN Netherlands Antilles), splits admin1 codes into country and subdivision parts, and checks unique keys, more than 240 countries and 3,000 subdivisions, and that every subdivision's country exists.
