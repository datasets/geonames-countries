"""Build CSV tables from the GeoNames country files in archive/.

Run from the repo root: python3 scripts/build.py
"""
import csv


def rows(name):
    with open(f"archive/{name}", encoding="utf-8") as f:
        return [line.rstrip("\n").split("\t") for line in f if line.strip() and not line.startswith("#")]


info = rows("countryInfo.txt")
info = [[v.strip() for v in r] for r in info]
names = {r[0]: r[4] for r in info}
# GeoNames keeps two entries for countries that no longer exist
DISSOLVED = {"CS": "Serbia and Montenegro, dissolved 2006", "AN": "Netherlands Antilles, dissolved 2010"}
countries = []
for r in info:
    (iso, iso3, isonum, fips, name, capital, area, pop, cont, tld, cur, curname, phone,
     pfmt, pregex, langs, gid, neighbours, eqfips) = r
    countries.append({
        "iso2": iso, "iso3": iso3, "iso_numeric": isonum, "fips": fips, "name": name, "capital": capital,
        "area_km2": area, "population": pop, "continent": cont, "tld": tld, "currency_code": cur,
        "currency_name": curname, "phone_code": phone, "postal_code_format": pfmt, "postal_code_regex": pregex,
        "languages": langs, "neighbours": neighbours,
        "neighbour_names": "; ".join(names.get(n, n) for n in neighbours.split(",") if n),
        "neighbour_count": len([n for n in neighbours.split(",") if n]),
        "geonameid": gid, "equivalent_fips": eqfips, "current": "false" if iso in DISSOLVED else "true"})

subdivisions = []
for code, name, ascii_name, gid in rows("admin1CodesASCII.txt"):
    cc, sub = code.split(".", 1)
    subdivisions.append({"code": code, "country_code": cc, "country": names.get(cc, ""), "admin1_code": sub,
                         "name": name, "ascii_name": ascii_name, "geonameid": gid})

tz = rows("timeZones.txt")[1:]  # first line is a header without "#"
timezones = [{"country_code": c, "country": names.get(c, ""), "time_zone": t, "gmt_offset_jan": jan,
              "dst_offset_jul": jul, "raw_offset": raw} for c, t, jan, jul, raw in tz]

# Checks: the build stops if any fails.
assert len(countries) > 240 and len({c["iso2"] for c in countries}) == len(countries)
assert len({s["code"] for s in subdivisions}) == len(subdivisions) > 3000
assert all(s["country"] for s in subdivisions), [s for s in subdivisions if not s["country"]][:3]
assert len({t["time_zone"] for t in timezones}) == len(timezones)

for name, data in (("countries", countries), ("subdivisions", subdivisions), ("time-zones", timezones)):
    with open(f"data/{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    print(name, len(data))
