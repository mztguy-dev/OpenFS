"""Makes assets/airports.tsv from the public domain lists of OurAirports.

Usage: python make_airports.py <folder with airports.csv, runways.csv,
countries.csv and regions.csv from https://ourairports.com/data/>
"""
import csv
import math
import pathlib
import re
import sys

FOOT = 0.3048
folder = pathlib.Path(sys.argv[1])
target = pathlib.Path(__file__).resolve().parent.parent / "assets" / "airports.tsv"


def rows(name):
    with open(folder / name, encoding="utf-8", newline="") as file:
        yield from csv.DictReader(file)


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def surface(text):
    """One letter: Asphalt, Concrete, Grass, graVel, Dirt or Water."""
    t = text.upper().strip()
    if t.startswith(("WAT",)):
        return "W"
    if t.startswith(("ASP", "BIT", "TAR", "PAVED", "MAC", "PEM", "B", "MET")):
        return "A"
    if t.startswith(("CON", "C", "PER", "BRI")) and not t.startswith(("CLA", "COR", "CRU")):
        return "C"
    if t.startswith(("GRV", "GVL", "GRAV", "CRU", "COR", "STONE", "GRAD", "PIC", "PIÇ")):
        return "V"
    if t.startswith(("G", "TUR", "SOD")):
        return "G"
    return "D"


def metres(latitude, longitude, latitude2, longitude2):
    east = math.radians(longitude2 - longitude) * math.cos(math.radians(latitude)) * 6_378_137
    return math.hypot(east, math.radians(latitude2 - latitude) * 6_367_000)


countries = {r["code"]: r["name"] for r in rows("countries.csv")}
regions = {r["code"]: r["name"] for r in rows("regions.csv")}
runways = {}
for r in rows("runways.csv"):
    length = number(r["length_ft"]) or 0.0
    names = [r["le_ident"].strip().upper(), r["he_ident"].strip().upper()]
    if r["closed"] == "1" or length < 400 or names[0].startswith("H"):
        continue
    corners = [number(r[k]) for k in ("le_latitude_deg", "le_longitude_deg", "he_latitude_deg", "he_longitude_deg")]
    if None in corners or not 0.6 < metres(*corners) / (length * FOOT) < 1.5:
        corners = [None] * 4
    width = number(r["width_ft"]) or (100 if length > 5000 else 60)
    heading = number(r["le_heading_degT"])
    moved = [number(r[k]) or 0.0 for k in ("le_displaced_threshold_ft", "he_displaced_threshold_ft")]
    fields = names + [f"{length * FOOT:.0f}", f"{min(width, 400) * FOOT:.0f}", surface(r["surface"]), r["lighted"]]
    fields += [f"{v:.6f}" if v is not None else "" for v in corners]
    fields += ["" if heading is None else f"{heading:.1f}"] + [f"{v * FOOT:.0f}" for v in moved]
    runways.setdefault(r["airport_ident"], []).append(",".join(f.replace(",", " ") for f in fields))

lines = []
for a in rows("airports.csv"):
    if a["type"] in ("closed", "heliport", "balloonport") or a["ident"] not in runways:
        continue
    code = clean(a["icao_code"] or a["gps_code"] or a["ident"]).upper()
    region, country = regions.get(a["iso_region"], ""), countries.get(a["iso_country"], "")
    place = ", ".join(clean(p) for p in (a["municipality"], region, country) if p and "unassigned" not in p.lower())
    altitude = (number(a["elevation_ft"]) or 0.0) * FOOT
    lines.append((code, clean(a["name"]), place, f'{float(a["latitude_deg"]):.6f}', f'{float(a["longitude_deg"]):.6f}',
                  f"{altitude:.0f}", ";".join(runways[a["ident"]])))
lines.sort(key=lambda line: line[0])
unique = {}
for line in lines:
    if line[0] not in unique or len(line[6]) > len(unique[line[0]][6]):
        unique[line[0]] = line
target.write_text("".join("\t".join(line) + "\n" for line in unique.values()), encoding="utf-8", newline="\n")
print(len(unique), "airports in", target)
