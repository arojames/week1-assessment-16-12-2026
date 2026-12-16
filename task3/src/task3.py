from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

def numpy_analysis():
    marks = np.array([[78, 85, 90], [88, 79, 92], [67, 75, 80], [95, 91, 89]])
    print("Marks shape:", marks.shape)
    print("Student averages:", marks.mean(axis=1))
    print("Subject averages:", marks.mean(axis=0))
    grace_marks = marks + 5
    print("After 5 grace marks:\n", grace_marks)
    weights = np.array([0.4, 0.35, 0.25])
    print("Weighted scores:", np.dot(grace_marks, weights))

def pandas_analysis():
    employees = pd.read_csv(DATA / "employees.csv")
    print("\n--- info() ---")
    employees.info()
    print("\n--- describe() ---")
    print(employees.describe(include="all"))
    print("\nloc sample:\\n", employees.loc[0:2, ["name", "salary"]])
    print("\niloc sample:\\n", employees.iloc[0:3, 0:3])
    print("\nSalary > 50000:\\n", employees[employees["salary"] > 50000])

    # Add the two missing salaries and one duplicate row requested by the assessment.
    dirty = employees.copy()
    dirty.loc[0, "salary"] = np.nan
    dirty.loc[1, "salary"] = np.nan
    dirty = pd.concat([dirty, dirty.iloc[[2]]], ignore_index=True)
    dirty["salary"] = dirty["salary"].fillna(dirty["salary"].median())
    dirty = dirty.drop_duplicates()
    dirty["id"] = dirty["id"].astype(int)
    dirty["salary"] = dirty["salary"].astype(float)
    dirty.to_csv(DATA / "employees_cleaned.csv", index=False)

    summary = dirty.groupby("department").agg(
        headcount=("id", "count"),
        average_salary=("salary", "mean"),
        maximum_salary=("salary", "max"),
    ).reset_index()
    print("\nDepartment summary:\\n", summary)
    summary.to_csv(REPORTS / "department_summary.csv", index=False)

    departments = pd.read_csv(DATA / "departments.csv")
    for how in ["inner", "left", "outer"]:
        merged = pd.merge(summary, departments, on="department", how=how)
        merged.to_csv(REPORTS / f"{how}_merge.csv", index=False)
        if how == "outer":
            no_employees = merged.loc[merged["headcount"].isna(), "department"].tolist()
            print("Departments with no employees:", no_employees)

    # Four charts, each with title, labels, legend and PNG output.
    plt.figure()
    plt.bar(summary["department"], summary["headcount"], label="Headcount")
    plt.title("Employee Headcount by Department")
    plt.xlabel("Department"); plt.ylabel("Employees"); plt.legend()
    plt.tight_layout(); plt.savefig(REPORTS / "bar_headcount.png"); plt.close()
    print("Insight: IT has the highest employee headcount.")

    plt.figure()
    plt.hist(dirty["salary"], bins=5, label="Salary")
    plt.title("Employee Salary Distribution")
    plt.xlabel("Salary"); plt.ylabel("Frequency"); plt.legend()
    plt.tight_layout(); plt.savefig(REPORTS / "histogram_salary.png"); plt.close()
    print("Insight: Salaries are concentrated in the middle-to-upper salary bands.")

    plt.figure()
    plt.scatter(dirty["id"], dirty["salary"], label="Employees")
    plt.title("Employee ID vs Salary")
    plt.xlabel("Employee ID"); plt.ylabel("Salary"); plt.legend()
    plt.tight_layout(); plt.savefig(REPORTS / "scatter_id_salary.png"); plt.close()
    print("Insight: Employee ID does not represent a meaningful salary trend.")

    plt.figure()
    ordered = summary.sort_values("department")
    plt.plot(ordered["department"], ordered["average_salary"], marker="o", label="Average salary")
    plt.title("Average Salary by Department")
    plt.xlabel("Department"); plt.ylabel("Average Salary"); plt.legend()
    plt.tight_layout(); plt.savefig(REPORTS / "line_average_salary.png"); plt.close()
    print("Insight: Finance has the highest average salary in this dataset.")

if __name__ == "__main__":
    numpy_analysis()
    pandas_analysis()
