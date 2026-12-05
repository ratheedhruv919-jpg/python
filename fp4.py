import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input().strip())

if not (2 <= n <= 50):
    print("Error: n must be between 2 and 50.")
else:
    records = []
    for _ in range(n):
        label, sales_str = input().strip().split()
        records.append({"Label": label, "Sales": float(sales_str)})

    df = pd.DataFrame(records)

    total_sales = df["Sales"].sum()
    max_idx = df["Sales"].idxmax()
    highest_label = df.loc[max_idx, "Label"]

    print(f"Total Sales: {total_sales:.2f}")
    print(f"Highest Sales Label: {highest_label}")

    plt.figure(figsize=(8, 5))
    plt.plot(df["Label"], df["Sales"], marker="o", linestyle="-", color="steelblue", linewidth=2)
    plt.title("Sales Trend Across Labels")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("sales_line.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Label", y="Sales", order=df["Label"], hue="Label", palette="viridis", legend=False)
    plt.title("Sales Comparison by Label")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_bar.png")
    plt.close()