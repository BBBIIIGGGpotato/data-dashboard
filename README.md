# Data Analysis Dashboard

A self-adaptive data analysis web app built with **Streamlit**. One-click Kaggle dataset integration, auto-detects column types, and generates interactive visualizations — no code changes needed when switching datasets.

## Features

- **One-click Kaggle** — Change one line to switch datasets, auto-download via kagglehub
- **Auto-adaptive UI** — Automatically detects numeric, categorical, and date columns
- **Interactive filters** — Sidebar category filter + date range picker
- **Multiple charts** — Bar chart, line chart (trend), scatter plot, pie chart
- **Data explorer** — Sortable data table, summary statistics

## Quick Start

```bash
git clone https://github.com/BBBIIIGGGpotato/data-dashboard.git
cd data-dashboard
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## How to Change Dataset

Edit **line 9** of `app.py`:

```python
KAGGLE_DATASET = "shivamb/netflix-shows"   # ← change this
```

Find any dataset on [Kaggle](https://www.kaggle.com/datasets) and copy the `author/dataset-name` from the URL.

| Dataset | Config |
|---|---|
| Netflix Movies & TV | `shivamb/netflix-shows` |
| Video Game Sales | `gregorut/videogamesales` |
| Spotify Music | `yamqwe/spotify-dataset-1921200-600k` |
| NYC Airbnb | `dgomonov/new-york-city-airbnb-open-data` |
| Weather Data | `alionsss/mst-weather` |

Title, charts, and filters all adapt automatically.

## Tech Stack

| Category | Tools |
|---|---|
| Framework | Streamlit |
| Data | pandas, NumPy |
| Visualization | Matplotlib |
| Data Source | kagglehub |
| Language | Python 3.11 |

## Project Structure

```
data-dashboard/
  app.py              # Main application (fully self-contained)
  requirements.txt    # Dependencies
  .gitignore
```

## License

MIT
