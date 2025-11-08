# CORD-19 Research Explorer

[![Streamlit App](https://img.shields.io/badge/Streamlit-App-brightgreen)](https://streamlit.io/) [![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

## Overview

This interactive web app analyzes the **CORD-19 dataset** (COVID-19 Open Research Dataset), a massive collection of ~1M+ scholarly papers on COVID-19, SARS-CoV-2, and related research. Built with Python, Pandas, Matplotlib/Seaborn, and Streamlit, it lets you explore trends like publication spikes (hello, 2021's 9K+ papers!), top journals (PLoS One leads the pack), common title words ("study" reigns supreme), and source distributions.

Perfect for beginners dipping into data analysis, cleaning, viz, and web apps. Assignment complete? Check—covers loading/exploring, cleaning (handled 28% null abstracts), analysis, and an interactive dashboard.

![Dashboard Screenshot](images/dashboard_preview.png) <!-- Add a screenshot of the app here for flair -->

## Key Findings

- **Pub Boom:** 2021 peaked at ~9K papers in our sample (pandemic research frenzy!).
- **Top Journal:** PLoS One (707 pubs), followed by Int J Environ Res Public Health.
- **Word Cloud Vibes:** "Study" (2.3K mentions), "patients" (1.4K)—classic research lingo.
- **Data Scoop:** From 50K sampled rows, cleaned to 24K (2019-2022 focus; avg abstract: 200 words).

| Metric                 | Value             |
| ---------------------- | ----------------- |
| Total Cleaned Papers   | 24,518            |
| Peak Year              | 2021 (9,298 pubs) |
| Null Abstracts Handled | 28% dropped       |
| Unique Journals        | ~500+             |

## Setup & Installation

1. **Clone the Repo:**

   ```
   git clone https://github.com/Fancy-nateku/cord19-explorer.git
   cd Frameworks_Assignment
   ```

2. **Create Virtual Env & Install Deps:**

   ```
   python -m venv venv
   source venv/bin/activate  # Linux/Mac; venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

3. **Download Dataset:**

   - Grab `metadata.csv` from [Kaggle CORD-19](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge) (or run the wget in the repo).
   - Run analysis: `python analysis.py` (generates cleaned CSV + PNGs).

4. **Launch App:**
   ```
   streamlit run app.py
   ```
   - Opens at `http://localhost:8501`. Filter years/journals/sources—watch it update live!

## Usage

- **Sidebar Filters:** Slide years (2019-2022), pick top journal, multiselect sources.
- **Metrics:** Total papers, avg abstract length, unique journals—refreshes on filter.
- **Preview:** Top 10 rows table (title, journal, year, word count).
- **Vizes:** Tabs for year trends (bar), journals (h-bar), words (bar), sources (pie)—all dynamic!

Example: Set 2020-2021 + "PLoS One" → ~1K papers, "study" word freq jumps.

## Files

| File                   | Description                                     |
| ---------------------- | ----------------------------------------------- |
| `analysis.py`          | Data load/clean/analysis/viz (Steps 1-4).       |
| `app.py`               | Streamlit dashboard (Step 5).                   |
| `report.md`            | Findings/reflections (Step 6—edit as needed).   |
| `cleaned_metadata.csv` | Processed dataset (~24K rows).                  |
| `images/`              | 4 PNG plots (time, journals, words, sources).   |
| `requirements.txt`     | Deps: pandas, matplotlib, seaborn, streamlit.   |
| `metadata.csv`         | Raw dataset (~1M rows—optional after sampling). |

## Challenges & Learnings

- **Data Drama:** 1.1GB file timeouts—fixed with sampling + AWS curl. Missing abstracts? Dropped 'em (72% kept—real-world win).
- **Viz Tweaks:** Matplotlib/seaborn quirks (e.g., "figsize" vs. "fig_size")—debugged incrementally.
- **Streamlit Magic:** Widgets make analysis interactive; caching sped loads. Key takeaway: Start small, test filters early.

Built for [Python Frameworks Assignment] by [Fancy Nateku]—fork & star if it sparks ideas!

## License

MIT—free to tweak, teach, or deploy.
