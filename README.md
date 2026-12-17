# valgdeltakelse

Statisk GitHub Pages-side som viser valgdeltakelsen ved kommunestyre- og fylkestingsvalgene i 2023 og 2019
i Innlandet, for fylket samlet og for hver kommune. Man kan velge enkeltkommuner, og valget lagres i URL-en
(for eksempel `#valg=fy&kommuner=3403,3405`). Data kommer fra [valgresultat.no](https://valgresultat.no/valg/2023/ko/innlandet).

## Innhold

- `docs/index.html` – siden: bryter mellom kommunestyre- og fylkestingsvalget, valg av kommuner, nøkkeltall,
  et diagram per kommune (2019 → 2023) og en sorterbar, søkbar tabell.
- `docs/data.json` – dataene siden leser.
- `scripts/fetch_data.py` – henter dataene på nytt fra valgresultat.no sitt API og skriver `docs/data.json`.

## Oppdatere data

```sh
python3 scripts/fetch_data.py
```

## Kjøre lokalt

```sh
cd docs && python3 -m http.server 8000
```

Åpne så http://localhost:8000.

## Publisere

I GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, velg `main` og mappen `/docs`.
