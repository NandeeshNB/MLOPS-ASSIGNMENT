import pandas as pd
df = pd.read_csv("data/raw.csv")
print(f"Before cleaning: {len(df)} rows")
df = df[df["amount"] >= 0]   # remove negative amounts
print(f"After cleaning: {len(df)} rows")
df.to_csv("data/clean.csv", index=False)
print("Saved data/clean.csv")