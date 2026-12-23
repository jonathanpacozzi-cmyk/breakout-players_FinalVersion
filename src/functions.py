"""All the functions of the project, shared by the notebooks.

Notebooks load them with:
    from src.functions import *

"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

from src import config


# =============================================================================
# 1. Building the player-season table (used in 02_build_panel)
# =============================================================================

def assign_season(dates):
    """Map dates to a season label. A season starts on 1 July.
    Example: 2023-09-02 -> 2023 and 2024-03-15 -> 2023 (both in season 2023/24)."""
    season = dates.dt.year                       # start with the year of each date
    before_july = dates.dt.month < 7             # True for January to June
    season[before_july] = season[before_july] - 1  # those dates belong to the previous season
    return season


# =============================================================================
# 2. Split, baseline and evaluation (used in 03_models, 04_results)
# =============================================================================

def temporal_split(table):
    """Split by season: train on the past, validate and test on later seasons."""
    train = table[table["season"] <= config.TRAIN_LAST_SEASON]
    validation = table[table["season"].isin(config.VALIDATION_SEASONS)]
    test = table[table["season"] == config.TEST_SEASON]
    return train, validation, test


def baseline_rule(table):
    """Simple rule without machine learning: young, already worth 1 M EUR, and playing more."""
    rule = (table["age"] <= 23) & (table["value"] >= 1_000_000) & (table["minutes_change"] > 0)
    return rule.astype(int)


def evaluate(y_true, y_pred):
    """Print the confusion matrix and the quality measures of Lecture 6 (slide 'Computing Quality Measures')."""
    print("confusion matrix\n", confusion_matrix(y_true=y_true, y_pred=y_pred))
    print("accuracy ", accuracy_score(y_true=y_true, y_pred=y_pred))
    print("precision", precision_score(y_true=y_true, y_pred=y_pred, zero_division=0))
    print("recall   ", recall_score(y_true=y_true, y_pred=y_pred))
    print("f1       ", f1_score(y_true=y_true, y_pred=y_pred))


def found_in_top(y_true, proba, n_alerts):
    """Number of real breakouts among the n_alerts players with the highest predicted probability."""
    proba = pd.Series(proba, index=y_true.index)
    top_players = proba.sort_values(ascending=False).head(n_alerts).index
    return y_true.loc[top_players].sum()


# ============================================================
# 3. Saving tables and figures for the report (used in 02, 03, 04)
# ============================================================

def save_table(table, name, caption, index=True):
    """Save a table in tables/ as LaTeX, to include in the report with \\input{}."""
    config.TABLES.mkdir(parents=True, exist_ok=True)
    table.to_latex(config.TABLES / (name + ".tex"), index=index, caption=caption,
                   label="tab:" + name, position="htbp", escape=True,
                   na_rep="-", float_format=lambda x: f"{x:.10g}")   # 0.18900 -> 0.189, missing -> -


def save_figure(name):
    """Save the current matplotlib figure in figures/ as PDF (sharp at any zoom in LaTeX)."""
    config.FIGURES.mkdir(parents=True, exist_ok=True)
    plt.savefig(config.FIGURES / (name + ".pdf"), bbox_inches="tight")
