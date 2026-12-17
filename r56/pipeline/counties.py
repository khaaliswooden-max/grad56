"""County geometries keyed by 5-digit FIPS.

Primary source: Census TIGER/Line 2023 counties. Fallback (used for the first
broadband run in phase 1, before the Census host was reachable): us-atlas 3.0.1 (npm), a TopoJSON redistribution of the Census
Bureau's 2017 cartographic boundary file, simplified to 1:10m. It is good enough
to assign ~600 m speed-test tiles to counties, but tiles on a county line can
land on the wrong side. Replace with the TIGER/Line 2023 county file once
www2.census.gov is reachable (see sources.yaml, `census-tiger-2023`).
"""
from __future__ import annotations

import json
import subprocess
import tarfile

import geopandas as gpd
from shapely.geometry import Polygon
from shapely.ops import unary_union

from common import WORK, fetch, log_archive, sha256, today

US_ATLAS = "us-atlas@3.0.1"


def _topo_to_geojson(topo: dict, obj: str) -> list[dict]:
    """Decode a quantized TopoJSON object to GeoJSON features (no extra deps)."""
    tf = topo.get("transform")
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for p in arc:
            if tf:
                x += p[0]
                y += p[1]
                pts.append((x * tf["scale"][0] + tf["translate"][0], y * tf["scale"][1] + tf["translate"][1]))
            else:
                pts.append(tuple(p))
        arcs.append(pts)

    def ring(idxs):
        out = []
        for i in idxs:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(seg if not out else seg[1:])
        return out

    feats = []
    for g in topo["objects"][obj]["geometries"]:
        if g["type"] == "Polygon":
            coords = [ring(r) for r in g["arcs"]]
        elif g["type"] == "MultiPolygon":
            coords = [[ring(r) for r in poly] for poly in g["arcs"]]
        else:
            continue
        feats.append({"type": "Feature", "id": g["id"], "properties": g.get("properties", {}),
                      "geometry": {"type": g["type"], "coordinates": coords}})
    return feats


def _geom(g: dict):
    """Build a valid (Multi)Polygon, dropping rings that simplification collapsed."""
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    parts = []
    for rings in polys:
        rings = [r for r in rings if len(r) >= 4]
        if rings:
            parts.append(Polygon(rings[0], rings[1:]).buffer(0))
    return unary_union(parts)


TIGER = "https://www2.census.gov/geo/tiger/TIGER2023/COUNTY/tl_2023_us_county.zip"


def load() -> gpd.GeoDataFrame:
    """TIGER/Line 2023 counties (matches RUCC 2023, incl. Connecticut planning regions)."""
    try:
        path = fetch(TIGER, WORK / "census" / "tl_2023_us_county.zip", source_id="census-tiger-2023")
    except Exception:  # noqa: BLE001
        return load_us_atlas()
    g = gpd.read_file(path)[["GEOID", "NAME", "geometry"]].rename(columns={"GEOID": "fips", "NAME": "name"})
    return g.to_crs("EPSG:4326")


def load_us_atlas() -> gpd.GeoDataFrame:
    d = WORK / "us-atlas"
    path = d / "package" / "counties-10m.json"
    if not path.exists():
        d.mkdir(parents=True, exist_ok=True)
        subprocess.run(["npm", "pack", US_ATLAS, "--silent"], cwd=d, check=True)
        tgz = next(d.glob("us-atlas-*.tgz"))
        with tarfile.open(tgz) as t:
            t.extractall(d, filter="data")
    log_archive({"source_id": "us-atlas-counties-2017", "url": f"npm:{US_ATLAS}/counties-10m.json",
                 "file": path.name, "retrieved_at": today(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    topo = json.loads(path.read_text())
    feats = _topo_to_geojson(topo, "counties")
    gdf = gpd.GeoDataFrame(
        {"fips": [f["id"] for f in feats], "name": [f["properties"].get("name") for f in feats]},
        geometry=[_geom(f["geometry"]) for f in feats], crs="EPSG:4326")
    return gdf
