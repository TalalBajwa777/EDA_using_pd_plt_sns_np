import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Employee" : ["Ali", "Butt", "Cihaan", "Elif", "Charlie","David"],
    "Age" : [25, 48, 40, 28, 35,41],
    "Salary" : [35000, 60000, 45000, 70000, 90000, 85000],
    "Years_of_Experience" : [2, 25, 15, 29, 28, 5]
}
df = pd.DataFrame(data)
print("Data Dictionary:")
print(df)
print("================================")

print("First 3 Rows of DataSet:")
print(df.head(3))
print("================================")

mean_salary = df["Salary"].mean()
print("Mean Salary of Employees:")
print(f"{mean_salary:.2f}")
print("================================")

median_salary = df["Salary"].median()
print("Median Salary of Employees:")
print(f"{median_salary:.2f}")
print("================================")

mode_salary = df["Salary"].mode()[0]
print("Mode Salary of Employees:")
print(f"{mode_salary:.2f}")
print("================================")

variance_exp = df["Years_of_Experience"].var()
print("Variance of Years of Experience:")
print(f"{variance_exp:.2f}")
print("================================")

std_deviation_exp = df["Years_of_Experience"].std()
print("Standard Deviation of Years of Experience:")
print(f"{std_deviation_exp:.2f}")
print("================================")

above_avg_salary = df[df["Salary"] > mean_salary]
print("Employees with Above Average Salary:")
print(above_avg_salary)
print("================================")

exp_salary = df[(df["Years_of_Experience"] >= 5) & (df["Salary"] < 50000)]
print("Employees with 5+ Years of Experience and Salary < 50000:")
print(exp_salary)
print("================================")

sort_age = df.sort_values(by="Age", ascending=False)
print("Employees Sorted by Age (Descending):")
print(sort_age)
print("================================")

Quartile_1 = df["Salary"].quantile(0.25)
Quartile_2 = df["Salary"].quantile(0.50)
Quartile_3 = df["Salary"].quantile(0.75)

print("First Quartile of Salary:")
print(f"{Quartile_1:.2f}")
print("================================")

print("Second Quartile of Salary:")
print(Quartile_2)
print("================================")

print("Third Quartile of Salary:")
print(Quartile_3)
print("================================")

IQR = Quartile_3 - Quartile_1
print("Interquartile Range (IQR) of Salary:")
print(IQR)
print("================================")

lower_outlier = Quartile_1 - 1.5 * IQR
upper_outlier = Quartile_3 + 1.5 * IQR

print("Lower Outlier for Salary:")
print(lower_outlier)
print("================================")

print("Upper Outlier for Salary:")
print(upper_outlier)
print("================================")

outliers = df[(df["Salary"] < lower_outlier) | (df["Salary"] > upper_outlier)]
print("Outliers in Salary:")
print(outliers)
print("================================")

highest_salary = df[df["Salary"] == df["Salary"].max()]
print("Employee with the Highest Salary:")
print(highest_salary)
print("================================")

max_experience = df["Years_of_Experience"].max()
highest_experience = df[df["Years_of_Experience"] == df["Years_of_Experience"].max()]
youngest_highest_exp = highest_experience[highest_experience["Age"] == highest_experience["Age"].min()]
print("Youngest Employee with the Highest Years of Experience:")
print(youngest_highest_exp)
print("================================")

print("Histogram of Salary:")
plt.figure(figsize=(6, 4))
plt.hist(df["Salary"], bins=6, color='skyblue', edgecolor='black')
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.grid(axis='y', linestyle='--', alpha=0.75)
plt.show()

print("Boxplot of Years of Experience:")
plt.figure(figsize=(6, 4))
sns.boxplot(x=df["Years_of_Experience"], color='purple')
plt.title("Boxplot of Years of Experience")
plt.xlabel("Years of Experience")
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.show()

print("Scatter Plot of Salary vs Years of Experience:")
plt.figure(figsize=(6, 4))
plt.scatter(df["Years_of_Experience"], df["Salary"], color='red', alpha=0.7)
plt.title("Salary vs Years of Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

print("Pair Plot of the DataFrame:")
sns.pairplot(df[["Age", "Salary", "Years_of_Experience"]])
plt.suptitle("Pair Plot of Age, Salary, and Years of Experience", y=1.02)
plt.show()

correlation_matrix = df[["Age", "Salary"]].corr()
print("Correlation Matrix between Age and Salary:")
print(correlation_matrix)
plt.figure(figsize=(6, 4))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap between Age and Salary")
plt.show()

