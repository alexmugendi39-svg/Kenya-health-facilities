import pandas as pd

df = pd.read_excel("data/raw/facilities.xlsx")

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

print("\n--- COUNTY DIAGNOSIS ---")
print("Unique counties:", df["County"].nunique())
print("\nMissing county:", df["County"].isnull().sum())
print("\nTop 10 counties:")
print(df["County"].value_counts().head(10))
print("\nBottom 10 counties:")
print(df["County"].value_counts().tail(10))

# STEP 5: Clean county names
df["County"] = df["County"].str.strip().str.title()
df["County"] = df["County"].replace({"Elegeyo-Marakwet": "Elgeyo-Marakwet"})

# Summary: facilities per county
summary = df["County"].value_counts().reset_index()
summary.columns = ["County", "Facilities"]

print("\n--- SUMMARY TABLE ---")
print(summary.head(10))
print(summary.tail(5))

# Save clean summary
summary.to_csv("data/clean/facilities_per_county.csv", index=False)
print("\nSaved: data/clean/facilities_per_county.csv")

print("\n--- FACILITY TYPE ---")
print(df["Facility type"].value_counts().head(10))

print("\n--- OWNER ---")
print(df["Owner"].value_counts().head(10))

print("\n--- KEPH LEVEL ---")
print(df["Keph level"].value_counts())

import matplotlib.pyplot as plt
import os

os.makedirs("output", exist_ok=True)

top10 = summary.head(10)

plt.figure(figsize=(10, 6))
plt.barh(top10["County"][::-1], top10["Facilities"][::-1])
plt.xlabel("Number of Facilities")
plt.title("Top 10 Counties by Health Facilities in Kenya")
plt.tight_layout()
plt.savefig("output/top10_counties.png")
print("\nSaved chart: output/top10_counties.png")