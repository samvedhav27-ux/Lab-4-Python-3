import pandas as pd
import numpy as np

n = int(input())

data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])

df = pd.DataFrame(data, columns=["category", "value"])

df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = df["value"].isna().sum()

df["value"] = df["value"].fillna(
    df.groupby("category")["value"].transform("mean")
)

print("Missing Values Filled:", missing_count)

averages = df.groupby("category")["value"].mean().sort_index()

print("Category Averages:")
for category, avg in averages.items():
    print(f"{category}: {avg:.2f}")

df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved to cleaned_data.csv")