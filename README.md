# 🏎️ F1 Analytics Intelligence Platform

Premium Formula 1 race analytics — momentum tracking, tire strategy intelligence, and automated race storytelling.

## Overview

Transform raw F1 telemetry (via FastF1) into an interactive intelligence dashboard:

```
Raw Lap Data → Clean & Validate → Features → Momentum → Insights → Race Story
```

**Current race:** Bahrain Grand Prix 2024

## Features

| Module | Description |
|--------|-------------|
| **Overview** | KPIs, team pace, position evolution, consistency tables |
| **Battles** | Head-to-head lap comparison + sector radar |
| **Momentum** | Rolling 5-lap momentum, rankings, heatmap |
| **Strategy** | Stint timeline, degradation analysis, undercut detection |
| **Race Story** | Auto-generated narratives + downloadable report |

## Project Structure

```
f1-analytics/
├── app/
│   ├── Home.py                 # Main Streamlit entry
│   ├── styles.css              # F1 dark theme
│   ├── utils.py                # Shared app helpers
│   └── pages/                  # Multi-page dashboard
├── src/
│   ├── config.py               # Config loader
│   ├── data/                   # Fetch, clean, load
│   ├── analytics/              # Momentum, strategy, stories
│   └── viz/                    # Plotly charts + F1 theme
├── scripts/
│   ├── fetch_laps.py           # FastF1 data extraction
│   ├── prepare_data.py         # Clean existing CSV
│   └── visualize.py            # Static PNG export
├── tests/
├── data/
├── config.yaml
└── requirements.txt
```

## Quick Start

### 1. Install dependencies

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### 2. Fetch or prepare data

**Option A — Full fetch from FastF1 (recommended):**
```bash
python scripts/fetch_laps.py
```

**Option B — Clean existing CSV:**
```bash
python scripts/prepare_data.py
```

### 3. Launch dashboard

```bash
streamlit run app/Home.py
```

Or use the legacy wrapper:
```bash
python scripts/dashboard.py
```

## Configuration

Edit `config.yaml` to change race, analytics parameters, or UI theme:

```yaml
race:
  year: 2024
  gp: Bahrain
  session: R

analytics:
  rolling_window: 5
  pit_lap_threshold_multiplier: 1.15
```

## Testing

```bash
pytest tests/ -v
```

## Tech Stack

- **Data:** FastF1, Pandas
- **Analytics:** Custom momentum, strategy, and story engines
- **UI:** Streamlit multi-page app with Plotly charts
- **Theme:** F1-inspired dark UI

## Roadmap

- [x] Modular architecture with clean data pipeline
- [x] Multi-page interactive dashboard
- [x] Lap validity filtering (pit/outlier exclusion)
- [x] Rich race story engine
- [x] Sector & degradation analytics
- [ ] Multi-race season engine
- [ ] Live timing mode
- [ ] LLM-powered race reports

## Author

**Maxi** — F1 Analytics & Data Intelligence
