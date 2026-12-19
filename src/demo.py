"""GeoJSON polygon ring checks and spherical distances (WGS84 lon/lat)."""
from pathlib import Path
from math import asin, cos, isfinite, radians, sin, sqrt
import argparse
import json

EARTH_RADIUS_KM = 6371.0088
BASE = Path(__file__).resolve().parents[1]

def lonlat(point: list[float]) -> tuple[float, float]:
    """Validate and return a longitude/latitude pair in decimal degrees."""
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError("Expected [longitude, latitude]")
    x, y = point
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v) for v in (x, y)) or not (-180 <= x <= 180 and -90 <= y <= 90):
        raise ValueError("Invalid WGS84 coordinate")
    return x, y

def distance_km(a: list[float], b: list[float]) -> float:
    """Return haversine distance in kilometers, not a routed distance."""
    x1,y1 = map(radians, lonlat(a)); x2,y2 = map(radians, lonlat(b))
    h = sin((y2-y1)/2)**2 + cos(y1)*cos(y2)*sin((x2-x1)/2)**2
    return 2*EARTH_RADIUS_KM*asin(sqrt(min(1,max(0,h))))

def ring_bounds(ring: list[list[float]]) -> list[float]:
    """Check basic closure and distinct vertices; return lon/lat bounds."""
    points = [lonlat(p) for p in ring]
    if len(points) < 4 or points[0] != points[-1] or len(set(points[:-1])) < 3:
        raise ValueError("Ring must close and have at least three distinct vertices")
    xs,ys = zip(*points)
    if max(xs)-min(xs) > 180:
        raise ValueError("Antimeridian-crossing rings are not supported")
    # Planar signed area in degree space only for degeneracy detection.
    if abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(points,points[1:]))) < 1e-12:
        raise ValueError("Degenerate ring")
    return [min(xs),min(ys),max(xs),max(ys)]

def summarize(data: dict) -> list[dict]:
    """Summarize single-ring polygons, rejecting unsupported geometry."""
    if data.get("type") != "FeatureCollection":
        raise ValueError("Expected FeatureCollection")
    result=[]
    for feature in data["features"]:
        g=feature["geometry"]
        if g["type"] != "Polygon" or len(g["coordinates"]) != 1:
            raise ValueError("Only single-ring Polygon is supported")
        bounds=ring_bounds(g["coordinates"][0])
        result.append({"id":feature["properties"]["id"],"bounds":bounds})
    return result

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,default=BASE/"data"/"sample.geojson")
    args=parser.parse_args()
    print(json.dumps(summarize(json.loads(args.input.read_text(encoding="utf-8"))),indent=2))

if __name__ == "__main__":
    main()
