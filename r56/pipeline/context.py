"""Context layer: who each county is, and which peer cohort it is scored in.

Not scored. Its only job is to make comparisons fair: a vendor serving remote
ranch counties is compared with vendors serving remote ranch counties.

Peer cohort (method v0) = USDA ERS Rural-Urban Continuum Code 2023 x Census region;
a region cohort with fewer than 15 counties falls back to the national cohort for its code.
RUCC 2023 codes 4-9 are nonmetro ("rural" in R56); 1-3 are metro and are scored
only as a reference group.

    4  nonmetro, urban pop 20,000+, adjacent to a metro area
    5  nonmetro, urban pop 20,000+, not adjacent
    6  nonmetro, urban pop 5,000-19,999, adjacent
    7  nonmetro, urban pop 5,000-19,999, not adjacent
    8  nonmetro, urban pop under 5,000, adjacent
    9  nonmetro, urban pop under 5,000, not adjacent

Sources:
  * USDA ERS RUCC 2023 (CSV)
  * Census Population Estimates Program, county totals (latest vintage)
"""
from __future__ import annotations

import pandas as pd

import counties
from common import DATA, WORK, fetch

RUCC_URLS = [  # linked from https://www.ers.usda.gov/data-products/rural-urban-continuum-codes (Dec 2026)
    "https://www.ers.usda.gov/media/5768/2023-rural-urban-continuum-codes.csv",
]
OUT = DATA / "context_county.csv"

REGION = {  # Census region by state FIPS
    **dict.fromkeys(["09", "23", "25", "33", "44", "50", "34", "36", "42"], "Northeast"),
    **dict.fromkeys(["17", "18", "26", "39", "55", "19", "20", "27", "29", "31", "38", "46"], "Midwest"),
    **dict.fromkeys(["10", "11", "12", "13", "24", "37", "45", "51", "54", "01", "21", "28", "47",
                     "05", "22", "40", "48"], "South"),
    **dict.fromkeys(["04", "08", "16", "30", "32", "35", "49", "56", "02", "06", "15", "41", "53"], "West"),
    "72": "Puerto Rico",
    **dict.fromkeys(["60", "66", "69", "78"], "Island Areas"),
}
MIN_COHORT = 15  # a region cohort smaller than this falls back to the national RUCC cohort


def load_rucc() -> pd.DataFrame:
    last = None
    for url in RUCC_URLS:
        try:
            path = fetch(url, WORK / "ers" / "rucc2023.csv", source_id="ers-rucc-2023")
            break
        except Exception as e:  # noqa: BLE001
            last = e
    else:
        raise RuntimeError(f"RUCC 2023 not reachable: {last}")
    raw = pd.read_csv(path, dtype=str, encoding="latin-1")
    # long format: FIPS, State, County_Name, Attribute, Value
    wide = raw.pivot_table(index="FIPS", columns="Attribute", values="Value", aggfunc="first").reset_index()
    wide["fips"] = wide["FIPS"].str.zfill(5)
    wide["rucc_2023"] = pd.to_numeric(wide["RUCC_2023"], errors="coerce").astype("Int64")
    return wide[["fips", "rucc_2023"]]


PEP_VINTAGES = [2025, 2024]  # Census county population estimates; first published wins


def load_population() -> pd.DataFrame:
    """Census Population Estimates Program, county totals: latest estimate and change since 2020."""
    for v in PEP_VINTAGES:
        url = f"https://www2.census.gov/programs-surveys/popest/datasets/2020-{v}/counties/totals/co-est{v}-alldata.csv"
        try:
            path = fetch(url, WORK / "census" / f"co-est{v}-alldata.csv", source_id=f"census-pep-v{v}")
        except Exception:  # noqa: BLE001
            continue
        df = pd.read_csv(path, dtype={"STATE": str, "COUNTY": str}, encoding="latin-1")
        df = df[df.SUMLEV == 50]
        out = pd.DataFrame({
            "fips": df.STATE.str.zfill(2) + df.COUNTY.str.zfill(3),
            "population": df[f"POPESTIMATE{v}"],
            "population_2020": df["ESTIMATESBASE2020"],
        })
        out["pop_change_since_2020"] = ((out.population / out.population_2020) - 1).round(4)
        out["population_source"] = f"Census PEP vintage {v} (July 1, {v})"
        return out
    raise RuntimeError("Census population estimates not reachable")


def build() -> pd.DataFrame:
    cty = counties.load()
    cty["state_fips"] = cty.fips.str[:2]
    cty["region"] = cty.state_fips.map(REGION)
    cty["land_sq_mi"] = (cty.to_crs("EPSG:5070").area / 2_589_988.11).round(1)  # approximate, simplified shapes
    df = pd.DataFrame(cty.drop(columns="geometry"))
    df = df.merge(load_rucc(), on="fips", how="left").merge(load_population(), on="fips", how="left")
    df["rural"] = df.rucc_2023.between(4, 9)
    df["cohort"] = df.apply(lambda r: f"RUCC{r.rucc_2023}-{r.region}" if pd.notna(r.rucc_2023) else None, axis=1)
    size = df.groupby("cohort").fips.transform("size")
    small = df.cohort.notna() & (size < MIN_COHORT)
    df.loc[small, "cohort"] = "RUCC" + df.loc[small, "rucc_2023"].astype(str) + "-US"
    df["density_per_sq_mi"] = (df.population / df.land_sq_mi).round(1)
    df.sort_values("fips").to_csv(OUT, index=False)
    return df


if __name__ == "__main__":
    d = build()
    print(len(d), "counties;", int(d.rural.sum()), "rural (RUCC 4-9);",
          int(((d.state_fips == "48") & d.rural).sum()), "rural in Texas")
    print(d.groupby("cohort").size().describe())
