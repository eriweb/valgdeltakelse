#!/usr/bin/env python3
"""Henter valgdeltakelse for kommunestyrevalget 2023 og 2019 i Innlandet fra valgresultat.no
og skriver resultatet til docs/data.json."""
import json
import time
import urllib.request
from pathlib import Path

API = "https://valgresultat.no/api"
FYLKE = "34"
YEARS = ["2023", "2019"]
OUT = Path(__file__).resolve().parent.parent / "docs" / "data.json"


def get(path: str) -> dict:
    req = urllib.request.Request(f"{API}{path}", headers={"User-Agent": "valgdeltakelse-script"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def summary(d: dict) -> dict:
    return {
        "stemmeberettigede": d.get("antallsb"),
        "stemmer": d["stemmer"]["total"],
        "frammoteProsent": d["frammote"]["prosent"],
    }


def main() -> None:
    fylke = {y: get(f"/{y}/ko/{FYLKE}") for y in YEARS}
    kommuner = {}
    for y in YEARS:
        for k in fylke[y]["_links"]["related"]:
            d = get(f"/{y}/ko/{FYLKE}/{k['nr']}")
            entry = kommuner.setdefault(k["nr"], {"nr": k["nr"], "navn": k["navn"]})
            entry[y] = summary(d)
            time.sleep(0.1)
    data = {
        "kilde": "https://valgresultat.no/valg/2023/ko/innlandet",
        "fylke": {"navn": fylke["2023"]["id"]["navn"], **{y: summary(fylke[y]) for y in YEARS}},
        "kommuner": sorted(kommuner.values(), key=lambda k: k["nr"]),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Skrev {len(data['kommuner'])} kommuner til {OUT}")


if __name__ == "__main__":
    main()
