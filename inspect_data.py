import pandas as pd

df = pd.read_csv("amr_data.csv")
print("Shape (rows, columns):", df.shape)
print("\nColumns:")
for i, col in enumerate(df.columns, 1):
    print(f"{i}. {col}")

print("\nFirst 3 rows:")
print(df.head(3))