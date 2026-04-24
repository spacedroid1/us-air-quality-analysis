# US Air Quality Trends: A 10-Year Analysis (2015–2024)

Analyzing EPA Air Quality Index data to identify which US communities face the worst air quality, how trends have shifted over a decade, and where environmental health resources should be focused.

## Key Findings

**1. National air quality is gradually improving — but wildfire years erase the gains.**  
The average US county gained roughly 30 more "Good" air quality days over the decade. However, major wildfire seasons (2020, 2021, 2023) consistently pull the average back down, particularly for West Coast communities.

![Trend Chart](visuals/trend_good_days.png)

**2. The worst chronic air quality is in California's inland valleys — not big coastal cities.**  
Riverside, San Bernardino, Kern, and Fresno counties have the highest typical-day AQI readings, driven by geographic basins that trap pollution, agricultural emissions, and extreme heat.

![Worst Counties](visuals/worst_counties.png)

**3. Wildfires create air quality emergencies but don't change the baseline.**  
West Coast counties see 60% more unhealthy days during wildfire years, with Max AQI readings jumping into hazardous territory (300+). But the median day barely changes — wildfires are a crisis response problem, not a chronic regulation problem.

![Wildfire Impact](visuals/wildfire_impact.png)

**4. An air quality divide is emerging across the US.**  
Northeastern states (Rhode Island, Pennsylvania, DC) improved dramatically. Southern Plains and Mountain West states (Oklahoma, Kansas, Colorado) got worse. The next frontier of air quality advocacy may need to shift from industrial Northeast cities to emerging challenges in the Plains and Mountain West.

![Equity Gap](visuals/equity_gap.png)

## Tools Used

- **SQL (SQLite)** — Data querying, aggregation, joins, window comparisons
- **Python (pandas)** — Data loading, cleaning, manipulation
- **matplotlib** — Portfolio-ready data visualization
- **Jupyter Notebook** — Analysis environment

## Dataset

**Source:** [EPA AirData — Annual AQI by County](https://aqs.epa.gov/aqsweb/airdata/download_files.html) (2015–2024)

- 11,125 rows covering 1,100+ counties across 54 states and territories
- Each row = one county in one year
- Includes AQI category day counts, summary statistics, and dominant pollutant breakdowns

## Project Structure

```
aqi-project/
├── README.md
├── data/
│   ├── raw/              # Original EPA CSV files (2015-2025)
│   ├── clean/            # Processed data
│   └── aqi.db            # SQLite database
├── notebooks/
│   ├── analysis.ipynb    # Main analysis notebook
│   ├── explore.py        # Initial data exploration
│   ├── setup_db.py       # Database creation script
│   └── queries.py        # SQL query development
└── visuals/              # Exported charts
```

## How to Run

1. Clone this repo
2. Install dependencies: `pip install pandas matplotlib notebook`
3. Download EPA data from the link above (Annual AQI by County, 2015–2024) into `data/raw/`
4. Run `python notebooks/setup_db.py` to create the database
5. Open `notebooks/analysis.ipynb` in Jupyter

---

*Built by Jin Kim Niu | [Portfolio](https://jinkimniu.framer.website) | [LinkedIn](https://www.linkedin.com/in/jin-kim-niu/)*
