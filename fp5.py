
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, mark1, mark2, mark3, attendance = input().split()

    records.append({
        "Name": name,
        "Subject1": int(mark1),
        "Subject2": int(mark2),
        "Subject3": int(mark3),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

df["Average"] = df[["Subject1", "Subject2", "Subject3"]].mean(axis=1)

df["Result"] = df.apply(
    lambda row: "Pass"
    if row["Subject1"] >= 40
    and row["Subject2"] >= 40
    and row["Subject3"] >= 40
    and row["Attendance"] >= 75
    else "Fail",
    axis=1
)

class_average = df["Average"].mean()

topper_index = df["Average"].idxmax()
topper_name = df.loc[topper_index, "Name"]

pass_count = (df["Result"] == "Pass").sum()

failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

print("Student Averages:")
for _, row in df.iterrows():
    print(f"{row['Name']}: {row['Average']:.2f}")

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper_name}")
print(f"Number of Students Passed: {pass_count}")
print("Failed Students:", ", ".join(failed_students) if failed_students else "None")

df.to_csv("student_report.csv", index=False, float_format="%.2f")
