# Predicting breakout players in the football transfer market

Advanced Data Analytics, HEC Lausanne, Autumn 2026. Individual project by Jonathan Pacozzi.

**Question.** Using only information available at the end of a season, can we predict which 
players will see their market value at least double during the following season?

## Repository structure

| Folder / file | Content |
|---|---|
| `notebooks/` | One notebook per stage, run in order (see below) |
| `src/` | Project code: `get_data.py` (downloads the raw data, run it once before the notebooks, use a link release), `config.py` (paths, breakout thresholds, seasons) and `functions.py` (all project functions) |
| `data/raw/` | Raw CSV files (not stored in the repository, see "Getting the data") |
| `data/processed/` | Cleaned tables, created by `02_build_panel` (not stored in the repository) |
| `output/tables/`, `output/figures/` | Every table (LaTeX) and figure (PDF) of the paper, created by the notebooks 02 to 04 (not stored in the repository) |
| `requirements.txt` | Python packages needed |

## Notebooks

| # | Notebook | Stage |
|---|---|---|
| 1 | `01_explore_data.ipynb` | Explore the raw data, first test of the target |
| 2 | `02_build_panel.ipynb` | Clean and build the player-season table (features and target) |
| 3 | `03_models.ipynb` | Baseline rule and comparison of the classification methods |
| 4 | `04_results.ipynb` | Final test on 2024, errors, forecast of the season 2025 |

Run `python -m src.get_data` first. Each notebook then runs from top to bottom in a fresh kernel.

## Getting the data

From the project folder, run:

```bash
python -m src.get_data
```

The script downloads a zip of the raw files (about 170 MB) from the GitHub Release of this repository,
unzips it into `data/raw/` and checks the number of rows of each file. If the files are already there,
it downloads nothing.

- Release: https://github.com/jonathanpacozzi-cmyk/breakout-players_FinalVersion/releases/tag/data-v1
- Files used: `appearances.csv`, `player_valuations.csv`, `players.csv`, `clubs.csv`, `competitions.csv`
  and `game_lineups.csv` (only a few rows are read, in `01_explore_data`).

**Source.** "Football Data from Transfermarkt" by David Cariboo (data from transfermarkt.com):
- Kaggle: https://www.kaggle.com/datasets/davidcariboo/player-scores

**If the download does not work.** Download the zip by hand from the Release page above, or download the
dataset from Kaggle (free account needed), then copy the six CSV files listed above into `data/raw/`.
Run `python -m src.get_data` again: it should print `OK` for every file. The project uses the frozen version
of mid-2026 (last appearance on 28 June 2026); a more recent Kaggle version may give different row counts
and slightly different results.

## Running the code

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.get_data               # download the raw data
jupyter lab
```

Using a virtual environment is recommended but not required: any Python environment
with the packages of `requirements.txt` works.
## Video presentation
The ~15-minute recording is too large for the repository (> 100 MB).
It is available here: [Video presentation (MP4)](https://github.com/jonathanpacozzi-cmyk/breakout-players_FinalVersion/releases/download/presentation-v1/PresentationVideo_JonathanPacozzi.mp4)
## Paper
The research paper is in [report/Pacozzi_breakout_report.pdf].

## Declaration of tools

Generative AI tools used are declared in the appendix of the paper.
