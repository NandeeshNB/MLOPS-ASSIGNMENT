import pandas as pd
import numpy as np
import os
np.random.seed(42)
n = 1000
transaction_id = range(1, n + 1)
amount = np.random.uniform(-10, 5000, n)          # some negatives on purpose
is_fraud = np.random.choice([0, 1], size=n, p=[0.95, 0.05])  # 5% fraud rate
df = pd.DataFrame({
    "transaction_id": transaction_id,
    "amount": amount,
    "is_fraud": is_fraud
})
os.makedirs("data", exist_ok=True)
df.to_csv("data/raw.csv", index=False)
print(f"Created data/raw.csv with {len(df)} rows")