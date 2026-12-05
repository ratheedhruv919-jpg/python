import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    parts = input().strip().split()
    name = parts[0]
    marks = float(parts[1]) if '.' in parts[1] else int(parts[1])
    attendance = float(parts[2]) if '.' in parts[2] else int(parts[2])
    records.append({"Name": name, "Marks": marks, "Attendance": attendance})

df = pd.DataFrame(records)

eligible_df = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible_df = eligible_df.sort_values(by=["Marks", "Name"], ascending=[False, True])

if eligible_df.empty:
    print("No Eligible Students")
else:
    print(eligible_df.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_df)}")