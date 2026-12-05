import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input().strip())
records = []

for _ in range(n):
    product, category, quantity_str, price_str = input().strip().split()
    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity_str),
        "UnitPrice": float(price_str)
    })

df = pd.DataFrame(records)
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

total_revenue = df["Revenue"].sum()

product_rev = df.groupby("Product", as_index=False)["Revenue"].sum()
product_rev = product_rev.sort_values(by=["Revenue", "Product"], ascending=[False, True])
top_product = product_rev.iloc[0]["Product"]
top_product_rev = product_rev.iloc[0]["Revenue"]

category_rev = df.groupby("Category", as_index=False)["Revenue"].sum()
category_rev = category_rev.sort_values(by="Category", ascending=True)

print(f"Total Revenue: {total_revenue:.2f}")
print(f"Highest Revenue Product: {top_product} ({top_product_rev:.2f})")
print("Category-wise Revenue:")
for _, row in category_rev.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

category_report = category_rev.copy()
category_report["Revenue"] = category_report["Revenue"].map(lambda x: f"{x:.2f}")
category_report.to_csv("category_report.csv", index=False)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=category_rev,
    x="Category",
    y="Revenue",
    order=category_rev["Category"],
    hue="Category",
    palette="viridis",
    legend=False
)
plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()