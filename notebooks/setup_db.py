import pandas as pd
import sqlite3
import os

#Load all CSVs
path = "data/raw/"
files = [f for f in os.listdir(path) if f.endswith(".csv")] 

all_data = []
for file in files:
    df = pd.read_csv(path + file)
    all_data.append(df)

df = pd.concat(all_data, ignore_index=True)

# Create a SQLite database and save the data to it
conn = sqlite3.connect("data/aqi.db")
df.to_sql("annual_aqi", conn, if_exists="replace", index=False)

# Verify it worked
result = pd.read_sql("SELECT COUNT(*) as total_rows FROM annual_aqi", conn)
print(f"Database created! Rows: {result['total_rows'][0]}")

conn.close()