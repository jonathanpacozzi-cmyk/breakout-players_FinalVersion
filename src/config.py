"""Shared paths and constants. Every notebook imports from here, so a threshold is changed in one place only."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "output" / "figures"
TABLES = ROOT / "output" / "tables"

# --- Definition of a "breakout" ---
# A player-season is a breakout if, one season later, the market value
# has at least doubled AND reaches at least 5 million euros.
# No minimum starting value: players who come "from nowhere" are kept on purpose.
REFERENCE_DATE = (7, 1)          # (month, day): last valuation known before 1 July each year
GROWTH_FACTOR = 2.0              # next value >= GROWTH_FACTOR * current value...
MIN_NEXT_VALUE = 5_000_000       # EUR: ...and next value >= MIN_NEXT_VALUE

# --- Temporal split (Lecture 4, "Splitting the Data"), done by season ---
TRAIN_LAST_SEASON = 2021           # train: seasons 2013 to 2021
VALIDATION_SEASONS = [2022, 2023]  # validation: compare and tune the models
TEST_SEASON = 2024                 # test: final score, used only once at the end

# --- Features used by the models (built in 02_build_panel) ---
FEATURES = ["minutes", "matches", "goals", "assists", "minutes_prev", "minutes_change",
            "late_share", "age", "value", "value_vs_max", "is_attack"]

# --- Season to forecast: players on 1 July 2026, answer known in summer 2027 ---
PREDICT_SEASON = 2025

RANDOM_STATE = 42
