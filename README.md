# ARA 1466 — Space Careers Compass

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Find your orbit in the space workforce.

A local compass for space careers: rate your skills (0–5), and it ranks eight real space-workforce paths — astrophysics, aerospace engineering, mission operations, space data, astrobiology, satellite systems, science communication and space policy — with a fit score, the exact skill gaps to close, and a next-step study plan for the best orbit. The hero is a set of career orbit paths you can scan at a glance.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Run

```sh
make demo
make serve   # http://127.0.0.1:14660
./bin/ara1466 plan exemplo/profile.json
./bin/ara1466 grafico assets/grafico.svg
./bin/ara1466 --version
```

The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1466","porta":14660}`
- `GET /api/demo` → deterministic offline demo JSON
- `POST /api/plan` → same analysis as the CLI, JSON in/out

## Example

Input: `exemplo/profile.json`. Demo headline: `Aerospace Engineering · 100/100`.

## Tests

```sh
make check
```

Tests cover the core logic, the three interface languages (same i18n keys in EN/PT/ES), the three READMEs and the deterministic chart.

## Privacy & honest limits

Local-first and private: binds only `127.0.0.1:14660`, standard library only, zero dependencies, no cloud, no telemetry, no external network. This is a planning aid, not professional advice; verify real-world details (careers, child safety, observing conditions, venues) with qualified people and official sources.

## License

MIT © 2026 allyxzs
