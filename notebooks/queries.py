import pandas as pd
import sqlite3

# This is Python — connects to the database file
conn = sqlite3.connect("data/aqi.db")

# Query how many counties have a Max AQI of over 300 sorted by highest to lowest
query = """
SELECT State, County, [Max AQI], Year
FROM annual_aqi
WHERE [Max AQI] > 300
ORDER BY [Max AQI] DESC
"""
# This is Python — sends the query to the database, gets results back
result = pd.read_sql(query, conn)
# This is Python — prints the results so you can see them
print(result.to_string())

# Count how many States have a Max AQI of over 300 sorted by highest to lowest
query2 = """
SELECT State, COUNT(*) as times_over_300
FROM annual_aqi
WHERE [Max AQI] > 300
GROUP BY State
ORDER BY times_over_300 DESC
"""
result2 = pd.read_sql(query2, conn)
print(result2.to_string())

query3 = """
SELECT County, COUNT(*) as counties_over_300
FROM annual_aqi
WHERE [Max AQI] > 300
GROUP BY County
ORDER BY counties_over_300 DESC
"""
result3 = pd.read_sql(query3, conn)
print(result3.to_string())

query4 = """
SELECT State, County, COUNT(*) as times_over_300
FROM annual_aqi
WHERE [Max AQI] > 300
GROUP BY State, County
ORDER BY times_over_300 DESC
LIMIT 15
"""
result4 = pd.read_sql(query4, conn)
print(result4.to_string())

#Q1) How has air quality changed over the years?
#Average per county each year, plus how many counties reported.
query5 = """
SELECT Year, 
       ROUND(AVG([Good Days]), 1) as avg_good_days,
       ROUND(AVG([Unhealthy Days]), 1) as avg_unhealthy_days,
       COUNT(*) as counties_reporting
FROM annual_aqi
WHERE Year < 2025
GROUP BY Year
ORDER BY Year
"""
result5 = pd.read_sql(query5, conn)
print(result5.to_string())

#Q2) Which counties consistently have the worst air quality?
#Average Median AQI Across all years for each state + county
query6 = """
SELECT State, County, ROUND(AVG([Median AQI]), 1) as avg_median_aqi
FROM annual_aqi
WHERE Year < 2025
GROUP BY State, County
ORDER BY avg_median_aqi DESC
LIMIT 15
"""
result6 = pd.read_sql(query6, conn)
print(result6.to_string())

#Q3) Compare west coast air quality in wildfire years (2020, 2021, 2023) vs non-wildfire years
query7 = """
SELECT
    CASE
        WHEN YEAR IN (2020, 2021, 2022) THEN 'Wildfire Year'
        ELSE 'Normal Year'
    END as year_type,
    ROUND(AVG([Unhealthy Days]), 1) as avg_unhealthy,
    ROUND(AVG([Max AQI]), 1) as avg_max_aqi,
    ROUND(AVG([Median AQI]), 1) as avg_median
FROM annual_aqi
WHERE State IN ('California', 'Oregon', 'Washington')
    AND Year < 2025
GROUP BY year_type
"""
result7 = pd.read_sql(query7, conn)
print(result7.to_string())

#Q4) Are some regions improving while others stay stuck?
query8 = """
SELECT State, Year, ROUND(AVG([Median AQI]), 1) as avg_median_aqi
FROM annual_aqi
WHERE YEAR IN (2015,2024)
GROUP BY State, Year
ORDER BY State
"""
result8 = pd.read_sql(query8, conn)
print(result8.to_string())

query9 = """
SELECT 
    a.State,
    a.avg_median_aqi as aqi_2015,
    b.avg_median_aqi as aqi_2024,
    ROUND(b.avg_median_aqi - a.avg_median_aqi, 1) as change
FROM 
    (SELECT State, ROUND(AVG([Median AQI]), 1) as avg_median_aqi 
     FROM annual_aqi WHERE Year = 2015 GROUP BY State) a
JOIN 
    (SELECT State, ROUND(AVG([Median AQI]), 1) as avg_median_aqi 
     FROM annual_aqi WHERE Year = 2024 GROUP BY State) b
ON a.State = b.State
ORDER BY change DESC
"""
result9 = pd.read_sql(query9, conn)
print(result9.to_string())

import matplotlib.pyplot as plt

trend_query = """
SELECT Year, 
       ROUND(AVG([Good Days]), 1) as avg_good_days,
       ROUND(AVG([Unhealthy Days]), 1) as avg_unhealthy_days
FROM annual_aqi
WHERE Year < 2025
GROUP BY Year
ORDER BY Year
"""
trend = pd.read_sql(trend_query, conn)

fig, ax = plt.subplots(figsize=(10, 6))

# Plot the line
ax.plot(trend['Year'], trend['avg_good_days'], 
        marker='o', linewidth=2.5, color='#2c7fb8', markersize=6)

# Highlight wildfire years
wildfire_years = [2020, 2021, 2023]
for year in wildfire_years:
    row = trend[trend['Year'] == year]
    ax.plot(row['Year'], row['avg_good_days'], 
            marker='o', color='#e34a33', markersize=10, zorder=5)

# Title and subtitle
ax.set_title('Average Good Air Quality Days per County', 
             fontsize=16, fontweight='bold', pad=20)
ax.text(0.5, 1.02, 'General upward trend, but wildfire years (red) reverse progress',
        transform=ax.transAxes, ha='center', fontsize=11, color='gray')

# Clean up the styling
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Average Good Days', fontsize=12)
ax.set_xticks(trend['Year'])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('visuals/trend_good_days.png', dpi=150, bbox_inches='tight')
print("Chart saved!")

# Wildfire impact chart — West Coast only
wildfire_query = """
SELECT Year, 
       ROUND(AVG([Unhealthy Days]), 1) as avg_unhealthy,
       ROUND(AVG([Max AQI]), 1) as avg_max_aqi
FROM annual_aqi
WHERE State IN ('California', 'Oregon', 'Washington')
    AND Year < 2025
GROUP BY Year
ORDER BY Year
"""
wf = pd.read_sql(wildfire_query, conn)

fig, ax = plt.subplots(figsize=(10, 6))

# Color each bar: red for wildfire years, gray for normal
colors = ['#e34a33' if y in [2020, 2021, 2023] else '#bdbdbd' for y in wf['Year']]
ax.bar(wf['Year'], wf['avg_unhealthy'], color=colors, width=0.7)

ax.set_title('West Coast: Average Unhealthy Air Days per County', 
             fontsize=16, fontweight='bold', pad=20)
ax.text(0.5, 1.02, 'Wildfire years (red) see dramatically more unhealthy days',
        transform=ax.transAxes, ha='center', fontsize=11, color='gray')

ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Average Unhealthy Days', fontsize=12)
ax.set_xticks(wf['Year'])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('visuals/wildfire_impact.png', dpi=150, bbox_inches='tight')
print("Wildfire chart saved!")


# Equity gap chart — top 10 improved vs top 10 worsened
# Filter out territories for cleaner chart
states_only = result9[~result9['State'].isin(
    ['Country Of Mexico', 'Virgin Islands', 'Puerto Rico'])]

top_improved = states_only.nsmallest(10, 'change')
top_worsened = states_only.nlargest(10, 'change')
equity = pd.concat([top_worsened, top_improved])

fig, ax = plt.subplots(figsize=(10, 8))
colors = ['#e34a33' if x > 0 else '#2c7fb8' for x in equity['change']]
ax.barh(equity['State'], equity['change'], color=colors)

ax.set_title('Which States Improved vs Got Worse? (2015 → 2024)', 
             fontsize=16, fontweight='bold', pad=20)
ax.text(0.5, 1.02, 'Change in average Median AQI — negative (blue) = air got cleaner',
        transform=ax.transAxes, ha='center', fontsize=11, color='gray')

ax.axvline(x=0, color='black', linewidth=0.8)
ax.set_xlabel('Change in Median AQI', fontsize=12)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('visuals/equity_gap.png', dpi=150, bbox_inches='tight')
print("Equity chart saved!")