Cuba has just one land neighbour: the United States, at Guantánamo Bay. Reference data for 252 countries and territories from GeoNames, the open geographical database: ISO and FIPS codes, capital, area, population, currency, calling code, the format of postal codes and a pattern to check them, languages spoken and the countries each one borders. GeoNames lists 14 land neighbours each for China and Russia, and none for 87 entries, mostly islands. Two more tables list the 3,865 first-level subdivisions (states, provinces, regions) and 418 time zones.

## What stands out

- **Most neighbours.** GeoNames lists 14 land neighbours each for China and Russia, 10 for Brazil, and 9 for Germany, Serbia (including Kosovo) and the Democratic Republic of the Congo.
- **Postal codes.** 200 of the 250 current countries and territories have a postal code format. The UK (and Jersey, Guernsey and the Isle of Man) allow six patterns plus the special code GIR 0AA.
- **Subdivisions.** Slovenia has the most first-level subdivisions (212 municipalities), then Russia (83) and Turkey (81).
- **Time zones.** The United States has 29 time-zone ids (IANA names such as America/Chicago), Russia 26 and Canada 23. Several ids can share one offset.

## Data

- `data/countries.csv`: one row per country or territory (252 rows), including Kosovo (code XK) and two entries for countries that no longer exist, Serbia and Montenegro and the Netherlands Antilles (`current` = false).
- `data/subdivisions.csv`: first-level administrative divisions (3,865 rows), with the GeoNames code (for example `US.CA`), names and GeoNames id.
- `data/time-zones.csv`: IANA time-zone ids by country (418 rows), with the offset from UTC on 1 January and 1 July 2026 and the standard offset.

For ISO codes alone, with many more name forms and organisation codes, see DataHub's [country-codes](https://datahub.io/core/country-codes) dataset; this one adds postal formats, neighbours, languages, subdivisions and time zones.

## Caveats

- **Populations and areas are GeoNames' figures**, updated irregularly from various sources; use national statistics or the UN for analysis.
- **Subdivision codes are not all ISO 3166-2.** GeoNames uses ISO codes for some countries and FIPS or its own codes for others.
- **Borders and names follow GeoNames**, which lists Kosovo, Western Sahara, Taiwan and the Palestinian Territory as separate entries; that is not a statement on their status. Its neighbour lists are not a verified border register: Greenland, for example, has none, although it shares a land border with Canada on Hans Island.
- **Some fields are as GeoNames gives them, untidy or out of date.** Calling codes are text (some with + or several codes); Kosovo's ISO codes are the user-assigned XK and XKX (numeric 0); a few time-zone offsets lag the IANA database (Windhoek's standard offset shows +1, IANA gives +2).

## Source and licence

GeoNames, [download.geonames.org/export/dump](https://download.geonames.org/export/dump/): `countryInfo.txt`, `admin1CodesASCII.txt` and `timeZones.txt`, last modified 12 December 2026, retrieved 12 December 2026.

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [GeoNames export readme](https://download.geonames.org/export/dump/readme.txt) says: "This work is licensed under a Creative Commons Attribution 4.0 License" and "The Data is provided "as is" without warranty or any representation of accuracy, timeliness or completeness." Credit: GeoNames (geonames.org).

Changes made here: tab-separated files converted to CSV with column names; neighbour names, neighbour counts and the `current` flag added; the subdivision code split into country and subdivision parts.

## Upkeep

Frozen snapshot, retrieved 12 December 2026. GeoNames updates these files daily; this copy does not update. The three source files are kept in the repository's `archive/` folder, and `scripts/build.py` rebuilds the tables from them.
