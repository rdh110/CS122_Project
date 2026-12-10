import csv
import sqlite3
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent / "data"
CSV_PATH = DATA_FOLDER / "Places_County_Data.csv"
DB_PATH = DATA_FOLDER / "places_2025.db"

MEASURES = ("OBESITY", "DIABETES", "LPA", "DEPRESSION", "SLEEP")


def number_or_none(value):
    value = value.strip()
    return float(value) if value else None


def import_county_data(csv_path=CSV_PATH, *, keep_download=False):
    counties = []
    estimates = []

    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            fips = row["CountyFIPS"].strip().zfill(5)
            if len(fips) != 5 or not row["CountyFIPS"].strip().isdigit():
                raise ValueError(f"Invalid county FIPS: {row['CountyFIPS']}")

            population = int(row["TotalPopulation"].replace(",", ""))
            counties.append(
                (fips, row["StateAbbr"], row["CountyName"], population)
            )

            for measure in MEASURES:
                for kind in ("Crude", "Adj"):
                    prevalence = number_or_none(row[f"{measure}_{kind}Prev"])
                    interval = row[f"{measure}_{kind}95CI"].strip() or None
                    estimates.append((fips, measure, kind, prevalence, interval))

    if not counties:
        raise ValueError("The CSV contains no county records.")

    connection = sqlite3.connect(DB_PATH)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        with connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute("""
                CREATE TABLE IF NOT EXISTS counties (
                    county_fips TEXT PRIMARY KEY,
                    state TEXT NOT NULL,
                    county_name TEXT NOT NULL,
                    population INTEGER NOT NULL
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS estimates (
                    county_fips TEXT REFERENCES counties(county_fips),
                    measure TEXT,
                    estimate_type TEXT,
                    prevalence REAL,
                    confidence_interval TEXT,
                    PRIMARY KEY (county_fips, measure, estimate_type)
                )
            """)
            connection.execute("DELETE FROM estimates")
            connection.execute("DELETE FROM counties")
            connection.executemany("INSERT INTO counties VALUES (?, ?, ?, ?)", counties)
            connection.executemany(
                "INSERT INTO estimates VALUES (?, ?, ?, ?, ?)", estimates
            )
            if keep_download:
                csv_path.replace(CSV_PATH)
    finally:
        connection.close()

    return len(counties)


if __name__ == "__main__":
    count = import_county_data()
    print(f"Saved {count:,} counties to {DB_PATH}")