# 🏎️ F1 Analytics Dashboard — Bahrain GP 2024

## 📊 Turning Formula 1 race telemetry into intelligence, momentum insights, and race storytelling.

---

## 🚀 Overview

This project is an advanced **Formula 1 data analytics and visualization system** built using Python and Streamlit.

It transforms raw F1 telemetry (via FastF1 API) into:

* 📊 Performance analytics
* 🚀 Momentum tracking
* ⚔️ Driver comparisons
* 🛞 Tire strategy intelligence
* 📈 Position evolution analysis
* 🔥 Race storytelling engine

Instead of static charts, this system builds a **Netflix-style race intelligence experience** where data becomes narrative.

---

## 🧠 Core Concept

Traditional F1 dashboards show:

> "What happened"

This system answers:

> "Who was improving?"
> "Who was fading?"
> "When did the race change?"

We convert:

```
Raw Lap Data → Features → Momentum → Insights → Race Story
```

---

## 🏁 Key Features

### 📊 1. Race Overview Dashboard

* Total drivers & teams
* Total laps completed
* Fastest average pace driver
* Team performance comparison

---

### 📈 2. Position Evolution Engine

* Lap-by-lap position tracking
* Full race progression visualization
* Overtake and consistency insights
* Race stability patterns

---

### ⚔️ 3. Driver Battle System

* Head-to-head lap time comparison
* Real-time pace gap visualization
* Dynamic driver selection

---

### 🚀 4. Momentum Engine (Core Feature)

* Rolling 5-lap pace smoothing
* Momentum scoring system:

  * Positive → improving pace
  * Negative → declining pace
* Driver-specific performance trends

---

### 🏆 5. Race Momentum Rankings

* Final race phase comparison
* Strongest finisher detection
* Biggest performance drop detection
* Full driver ranking table

---

### 🛞 6. Tire Strategy Intelligence

* Stint-based breakdown (Soft / Medium / Hard)
* Lap range visualization per compound
* Strategy timeline mapping
* Race execution analysis

---

### 🔥 7. Race Momentum Heatmap

* Driver vs Lap performance matrix
* Green → improving pace
* Red → degrading pace
* Visual race flow analysis

---

### 🧠 8. Race Story Engine (AI Layer)

Automatically generates race insights such as:

* Strongest finisher of the race
* Biggest performance fade
* Most consistent driver
* Hidden momentum shifts

Transforms analytics into readable race narratives.

---

## 🏗️ Tech Stack

| Layer           | Tools               |
| --------------- | ------------------- |
| Data Source     | FastF1 API          |
| Data Processing | Pandas              |
| Visualization   | Matplotlib, Seaborn |
| Dashboard       | Streamlit           |
| Environment     | Python 3.10+        |
| Caching         | FastF1 Cache System |

---

## 📁 Project Structure

```
f1-analytics/
│
├── data/
│   └── bahrain_laps.csv          # Processed race dataset
│
├── scripts/
│   ├── fetch_laps.py             # FastF1 data extraction
│   ├── fetch_data.py            # Standings data fetch
│   ├── visualize.py             # Static plots (optional)
│   └── dashboard.py             # Main Streamlit app
│
├── cache/                        # FastF1 cached telemetry
├── venv/                         # Python environment
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/f1-analytics.git
cd f1-analytics
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate   # Windows
source venv/bin/activate # Mac/Linux
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Required Dependencies

```txt
streamlit
pandas
matplotlib
seaborn
fastf1
numpy
```

---

## ▶️ How to Run

### Step 1: Fetch F1 Race Data

```bash
python scripts/fetch_laps.py
```

This generates:

```
data/bahrain_laps.csv
```

---

### Step 2: Launch Dashboard

```bash
streamlit run scripts/dashboard.py
```

---

## 📊 Sample Insights Generated

* 🏁 Red Bull showed strongest early-race stability
* 🚀 McLaren displayed highest late-race momentum
* 📉 Some drivers experienced significant degradation in final stint
* 🛞 Tire strategy heavily influenced race performance outcomes
* ⚡ Momentum shifts clearly indicate race turning points

---

## 🔥 Advanced Analytics Concepts Used

### 📈 Rolling Window Momentum

Captures short-term performance trends using:

* 5-lap moving average
* Pace difference modeling

---

### 🧠 Feature Engineering

* Lap Time → Pace Index
* Lap Time → Momentum Score
* Position → Race pressure
* Stint → Tire degradation proxy

---

### 🔥 Race Story Generation

Transforms numerical outputs into:

* Performance insights
* Driver narratives
* Race summaries

---

## 🧭 Future Roadmap

### 🚀 Phase 2 — Multi-Race System

* Full 2024 season analysis
* Race-by-race comparison
* Championship momentum tracking

---

### 📡 Phase 3 — Live Data System

* Real-time race telemetry ingestion
* Live dashboard updates during races

---

### 🛞 Phase 4 — Tire Degradation Model

* Advanced stint decay analysis
* Undercut/overcut detection

---

### 🤖 Phase 5 — AI Race Analyst

* Automatic race report generation
* Predictive performance modeling

---

## 🎯 Project Vision

To build a **Formula 1 Intelligence Platform** that evolves from:

> 📊 Data Visualization → 🧠 Performance Intelligence → 🏎️ Race Storytelling System

---

## 👨‍💻 Author

**Maxi**

Passionate about:

* AI Systems
* Data Science
* Formula 1 Analytics
* Intelligent Visualization Systems

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🔗 Share on LinkedIn
* 🚀 Connect for collaboration

---

## 🏁 Final Note

This is not just a dashboard.

It is the foundation of a **full F1 analytics intelligence system** that will scale into:

* multi-season analysis
* live race tracking
* predictive racing insights

---

If you want next step after GitHub push, I can help you:

* write a **viral LinkedIn post**
* design **GitHub repo banner**
* or plan **Season Engine V1 architecture**

Just say 👍
