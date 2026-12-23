"""Download the raw data of the project into data/raw/.


The files come from the Transfermarkt dataset (dcaribou/transfermarkt-datasets on Kaggle,
frozen in mid-2026). A copy of the exact version used in this project is stored in a
GitHub Release, so no Kaggle account is needed.
"""
import sys
import zipfile
from pathlib import Path

import requests

sys.path.append(str(Path(__file__).resolve().parents[1]))   # project folder, so that "from src import config" works
from src import config

# Public link to the zip of the raw files (GitHub Release of this repository)
URL = "https://github.com/jonathanpacozzi-cmyk/breakout-players_FinalVersion/releases/download/data-v1/raw_data.zip"

# Files used by the notebooks, with their number of data rows in the version used here
EXPECTED_ROWS = {
    "appearances.csv": 1_894_350,
    "player_valuations.csv": 656_301,
    "players.csv": 50_149,
    "clubs.csv": 796,
    "competitions.csv": 65,
    "game_lineups.csv": 3_179_016,
}


def count_rows(path):
    """Number of data rows in a CSV file (all lines minus the header)."""
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f) - 1


# 1. Create data/raw/ if needed
config.DATA_RAW.mkdir(parents=True, exist_ok=True)

# 2. Download and unzip only if some files are missing
missing = [name for name in EXPECTED_ROWS if not (config.DATA_RAW / name).exists()]

if not missing:
    print("All files are already in data/raw/: nothing to download.")
else:
    print("Missing files:", missing)
    zip_path = config.DATA_RAW / "raw_data.zip"
    print("Downloading the data (about 170 MB, it can take a few minutes)...")
    response = requests.get(URL)
    response.raise_for_status()          # stop with an error if the download failed
    zip_path.write_bytes(response.content)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(config.DATA_RAW)
    zip_path.unlink()                    # delete the zip, keep only the CSV files
    print("Download finished.")

# 3. Check that each file has the expected number of rows
print()
for name, expected in EXPECTED_ROWS.items():
    rows = count_rows(config.DATA_RAW / name)
    status = "OK" if rows == expected else "DIFFERENT (expected " + str(expected) + ")"
    print(f"{name:25} {rows:>10,} rows   {status}")
