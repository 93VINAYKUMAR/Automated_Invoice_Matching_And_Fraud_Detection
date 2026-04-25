import pandas as pd

df = pd.read_csv("invoice_dataset.csv")

# Example: if you have a Vendor column
if "Vendor" in df.columns:
    df["PO_Number"] = df["Vendor"].astype(str).str[:3].str.upper() + "_" + (df.index + 1000).astype(str)
else:
    df["PO_Number"] = ["PO" + str(1000 + i) for i in range(len(df))]

df.to_csv("invoice_dataset_with_po.csv", index=False)

print("Vendor-based PO numbers added!")
import os
print(os.getcwd())