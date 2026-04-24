import pandas as pd
import os

#Step 1: Check that the raw folder has the listed CSV files
path = "data/raw/"
files = [f for f in os.listdir(path) if f.endswith(".csv")]
print (f"Found {len(files)} files:")
print (files)

#Step 2: Load all CSV files and combine into one dataframe
all_data =[]
for file in files:
    df = pd.read_csv(path + file)
    all_data.append(df)
    print(f"{file}: {len(df)} rows")

df = pd.concat(all_data, ignore_index=True)
print(f"\nTotal rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# Step 3: Look at the first few rows
print(df.head())

# Step 4: How big is this data and what types are we working with?
print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
print(f"\nYears covered: {df['Year'].min()} to {df['Year'].max()}")
print(f"Number of states: {df['State'].nunique()}")
print(f"Number of unique counties: {df[['State','County']].drop_duplicates().shape[0]}")

# Step 5: Check for missing values
print(df.isnull().sum())