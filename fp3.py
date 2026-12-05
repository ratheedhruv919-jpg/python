import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    category, value = input().strip().split()
    records.append({"Category": category, "Value": value})

df = pd.DataFrame(records)

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = int(df["Value"].isna().sum())

df["Value"] = df["Value"].fillna(df.groupby("Category")["Value"].transform("mean"))

df.to_csv("cleaned_data.csv", index=False)

category_means = df.groupby("Category")["Value"].mean().sort_index()

print(f"Missing values filled: {missing_count}")
print("Final category averages:")
for category, avg in category_means.items():
    print(f"{category}: {avg:.2f}")