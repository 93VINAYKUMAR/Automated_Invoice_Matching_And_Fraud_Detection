import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "Invoice_ID": [f"INV{i}" for i in range(n)],
    "Vendor": np.random.choice(["Vendor_A", "Vendor_B", "Vendor_C"], n),
    "Amount": np.random.randint(1000, 50000, n),
    "Invoice_Date": pd.date_range(start="2023-01-01", periods=n, freq="D"),
    "Payment_Status": np.random.choice(["Paid", "Unpaid"], n),
}

df = pd.DataFrame(data)

# Introduce fraud cases
df["Fraud_Flag"] = 0
fraud_indices = np.random.choice(n, size=50, replace=False)
df.loc[fraud_indices, "Fraud_Flag"] = 1

# Add anomalies
df.loc[fraud_indices, "Amount"] *= 3

df.to_csv("invoice_dataset.csv", index=False)

print("Dataset created!")
import os
print(os.getcwd())