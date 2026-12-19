# GeoAI Toolbox

[![Python checks](https://github.com/sadeghnejad1/GeoAI-Toolbox/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/sadeghnejad1/GeoAI-Toolbox/actions/workflows/ci.yml) [![Releases](https://img.shields.io/github/v/release/sadeghnejad1/GeoAI-Toolbox)](https://github.com/sadeghnejad1/GeoAI-Toolbox/releases)

Small, transparent utilities for geospatial data validation and distance calculation.

| Function | Purpose |
|---|---|
| `lonlat` | Validate longitude/latitude bounds |
| `distance_km` | Haversine distance in kilometers |
| `ring_bounds` | Validate basic polygon ring closure, degeneracy and bounds |
| `summarize` | Summarize supported GeoJSON features |

## Example output

![Actual demonstration output from the bundled synthetic sample](docs/demo.svg)


## Example

`python -m src.demo --input data/sample.geojson` prints polygon IDs and bounding boxes. The three artificially constructed polygons use WGS84 longitude/latitude order in decimal degrees. Bounds are not area measurements. Haversine measures spherical straight-line distance, not road distance or ellipsoidal geodesics.

## Limitations

Only one exterior ring per polygon is accepted. Holes, multipolygons, antimeridian crossings and full topological self-intersection validation are not supported. Use a proper GIS topology library for production validation. Complexity is linear in the number of vertices. 

## Quick start

Python 3.12 is the tested runtime. From this repository directory:

```bash
python -m venv .venv
```

Activate with `.venv\Scripts\activate` (Windows CMD) or `source .venv/bin/activate` (macOS/Linux), then:

```bash
python -m pip install -r requirements.txt
python -m src.demo
python -m unittest discover -s tests -v
```

The demonstration works without accounts, credentials or external data services. The workflow under `.github/workflows/ci.yml` repeats the compile, unit-test and CLI checks on GitHub.

## Data and responsible use

See [DATA.md](DATA.md). Bundled data is synthetic and generated for illustration, not field measurements, and contains no private research files. Do not commit credentials or restricted data. There is no claim of operational hazard prediction, validated scientific performance, or reproduction of the author's published findings.

## About

Mostafa Sadeghnejad, Ph.D. | GeoAI and geospatial data science

[MikeGeoAI](https://mikegeoai.com/) · [Research Lab](https://mikegeoai.com/lab.html) · [GitHub profile](https://github.com/sadeghnejad1)
