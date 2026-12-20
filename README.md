# 🎵 France Top 50 Playlist Analysis

### Audience Sensitivity, Content Compliance & Format Preference Analysis

An exploratory data analytics project that investigates the characteristics of tracks appearing in the France Top 50 playlist using Python, Pandas, Streamlit, and Plotly.

---

## 📌 1. Project Overview

Music streaming platforms generate large amounts of data that can help us understand music trends, track characteristics, and playlist patterns.

This project analyzes the France Top 50 playlist dataset to explore track popularity, duration, explicit-content classification, album formats, and playlist rankings over time.

An interactive dashboard was developed using Streamlit to make the analysis easier to understand. Users can apply filters, compare different categories, and explore visual patterns without manually examining thousands of records.

The project focuses on exploratory analysis and data visualization rather than making assumptions about listener behavior.

---

## 🎯 2. Project Objectives

The main objectives are:

- Analyze track popularity and duration.
- Compare explicit and clean tracks.
- Examine single and album distributions.
- Explore relationships between track duration and popularity.
- Investigate playlist ranking patterns.
- Understand how track characteristics vary over time.
- Build an interactive dashboard for data exploration.
- Identify data quality issues and document analytical limitations.

---

## 📂 3. Dataset Description

**Dataset:** `Atlantic_France.csv`

The dataset contains approximately 27,800 records and 10 columns.

| Column | Description |
|---|---|
| date | Date of playlist entry |
| position | Track position in the playlist |
| song | Song title |
| artist | Artist name |
| popularity | Track popularity score |
| duration_ms | Track duration in milliseconds |
| album_type | Release format, such as single or album |
| total_tracks | Total tracks in the album |
| is_explicit | Explicit-content classification |
| album_cover_url | Album cover image URL |

### Dataset Coverage

- Original records: 27,800
- Original features: 10
- Unique playlist dates: 555
- Unique song names: 695
- Unique artists: 325
- Date range: 18 May 2024 – 27 November 2025

---

## 🧹 4. Data Cleaning & Preparation

Data cleaning was performed using Python and Pandas.

The main steps included:

1. Loading the original CSV dataset.
2. Converting date values into datetime format.
3. Identifying missing values.
4. Detecting and removing exact duplicate records.
5. Checking playlist positions.
6. Investigating unusual record counts.
7. Validating the cleaned dataset.
8. Exporting the cleaned data into `Atlantic_France_Cleaned.csv`.

### Data Cleaning Results

| Check | Result |
|---|---:|
| Original records | 27,800 |
| Exact duplicate records removed | 19 |
| Cleaned records | 27,781 |
| Remaining exact duplicates | 0 |
| Missing song values | 1 |
| Invalid dates | 0 |
| Positions outside Top 50 | 0 |

### Data Quality Observations

One unusual pattern was identified for 1 March 2025, when 81 records remained after duplicate removal instead of the usual 50.

Further investigation showed that multiple different tracks appeared at some of the same playlist positions.

Since the dataset does not provide enough information to establish why this happened, these records were retained rather than automatically deleted.

One record also contains a missing song title, along with zero popularity and zero duration. This record was preserved instead of guessing the missing information.

---

## 📊 5. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was conducted to understand the distribution and relationships between different dataset variables.

### A. Popularity Analysis

- Average popularity: 76.64
- Median popularity: 75
- Minimum popularity: 0
- Maximum popularity: 100

The analysis also examined popularity across different playlist ranking groups.

| Playlist Position | Average Popularity |
|---|---:|
| Top 10 (1–10) | 78.27 |
| Positions 11–25 | 77.76 |
| Positions 26–50 | 75.32 |

The Top 10 group had the highest average popularity among these ranking groups.

### B. Explicit vs Clean Track Analysis

| Content Category | Records | Average Popularity |
|---|---:|---:|
| Explicit | 15,629 | 73.33 |
| Clean | 12,152 | 80.90 |

Key observation:

Clean tracks had a higher average popularity score than explicit tracks in this dataset.

However, this is an observed association and does not establish that explicit-content classification causes differences in popularity.

### C. Album Format Analysis

| Album Type | Records | Average Popularity |
|---|---:|---:|
| Single | 13,086 | 80.74 |
| Album | 14,686 | 72.99 |
| Compilation | 9 | 79.33 |

Single records showed a higher average popularity than album records.

Compilation records were relatively few, so their average should be interpreted cautiously.

### D. Track Duration Analysis

| Statistic | Duration |
|---|---:|
| Average duration | 3.09 minutes |
| Median duration | 3.00 minutes |
| Minimum duration | 0 minutes |
| Maximum duration | 9.12 minutes |

The analysis also explored whether track duration showed an observable relationship with popularity.

---

## 📈 6. Interactive Dashboard

The project includes an interactive dashboard developed using Streamlit.

### Dashboard Filters

Users can explore the dataset using:

- **Date Range:** Select a specific period.
- **Playlist Rank:** Choose Top 10, Top 25, or Top 50.
- **Explicit Content:** Select All, Explicit Only, or Clean Only.
- **Album Type:** Select All, Singles, or Albums.

### Key Performance Indicators

The dashboard displays:

- Filtered track count.
- Average popularity.
- Average track duration.
- Explicit-content share.

### Data Visualizations

The dashboard includes:

| Visualization | Purpose |
|---|---|
| Explicit vs Clean Pie Chart | Compare content classifications |
| Single vs Album Bar Chart | Examine release format distribution |
| Duration Histogram | Understand track duration distribution |
| Duration vs Popularity Scatter Plot | Explore the relationship between duration and popularity |
| Album Size vs Popularity Scatter Plot | Examine album size and track popularity |

### Additional Features

- Missing-value summary.
- Filtered dataset preview.
- Interactive charts.
- Dynamic filtering and KPI updates.

---

## 🛠️ 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data manipulation and cleaning |
| Streamlit | Interactive dashboard development |
| Plotly | Interactive visualizations |
| VS Code | Development environment |
| GitHub | Project version control and hosting |

---

## 📁 8. Project Structure

```text
france-top50-analysis/
│
├── Atlantic_France.csv
├── Atlantic_France_Cleaned.csv
│
├── data_exploration.py
├── data_cleaning.py
├── eda_analysis.py
├── eda_visualizations.py
│
├── app.py
├── requirements.txt
└── README.md
```

### File Descriptions

- `Atlantic_France.csv` – Original dataset.
- `Atlantic_France_Cleaned.csv` – Cleaned dataset used by the dashboard.
- `data_exploration.py` – Initial dataset exploration.
- `data_cleaning.py` – Data cleaning and validation.
- `eda_analysis.py` – Exploratory statistical analysis.
- `eda_visualizations.py` – EDA charts and visualizations.
- `app.py` – Main Streamlit dashboard application.
- `requirements.txt` – Required Python packages.
- `README.md` – Project documentation.

---

## 🚀 9. Installation & Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Ayushi132-tech/france-top50-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd france-top50-analysis
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser at:

`http://localhost:8501`

---

## ⚠️ 10. Project Limitations

This project is based on the available France Top 50 playlist dataset and has several limitations.

- Explicit-content labels do not directly measure audience sensitivity.
- Popularity scores do not necessarily represent actual listener preferences.
- The dataset does not contain individual listener demographic information.
- Observed relationships do not establish cause and effect.
- Artist names and song titles have not been fully standardized.
- Unusual playlist record counts require further investigation.
- The dataset alone cannot explain why a particular track becomes popular.

Therefore, the findings should be interpreted as exploratory observations rather than definitive conclusions about audience behavior.

---

## 🔮 11. Future Improvements

Potential improvements include:

- Adding more detailed statistical analysis.
- Exploring popularity trends over time.
- Adding artist-level comparisons.
- Improving chart descriptions and dashboard design.
- Adding additional interactive filters.
- Deploying the dashboard online.
- Documenting further analytical findings.

---

## 📌 12. Project Status

**Current Status: Dashboard Developed and Tested Locally**

Completed:
- Dataset exploration.
- Data cleaning and validation.
- Exploratory data analysis.
- Data visualizations.
- Interactive Streamlit dashboard.
- Initial project documentation.

In Progress:
- Final documentation improvements.
- Online dashboard deployment.
- Final project review.

---

## 👩‍💻 Author

**Ayushi**

Data Analytics Internship Project

GitHub Repository:  
https://github.com/Ayushi132-tech/france-top50-analysis

---

*This project was developed for educational and analytical purposes using Python-based data analysis and visualization techniques.*