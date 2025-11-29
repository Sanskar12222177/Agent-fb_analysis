import pandas as pd

df = pd.read_csv("data/synthetic_fb_ads.csv")   # your file name
print("\n--- COLUMN NAMES FOUND IN YOUR CSV ---\n")
print(df.columns.tolist())

print("\n--- FIRST 5 ROWS ---\n")
print(df.head())
