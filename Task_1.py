
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")


# 1. Bar Chart - Average Salary per Department


avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    avg_salary.index,
    avg_salary.values,
    color="skyblue",
    edgecolor="black"
)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.2f")

plt.tight_layout()
plt.savefig("1_average_salary.png")
plt.close()

# 2. Histogram - Salary Distribution


plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("2_salary_histogram.png")
plt.close()

# 3. Scatter Plot - ID vs Salary and Coloured by Department


plt.figure(figsize=(8, 5))

for dept in df["department"].unique():

    dept_data = df[df["department"] == dept]

    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=dept
    )

plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()
plt.savefig("3_employee_scatter.png")
plt.close()



# 4. Line Chart - Monthly Sales January to June


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linestyle="-",
    linewidth=2,
    markersize=8
)

plt.title("Monthly Sales (January to June)")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()
plt.savefig("4_monthly_sales.png")
plt.close()


print("All 4 charts saved successfully!")
