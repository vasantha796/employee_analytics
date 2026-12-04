
import pandas as pd

from utils.analysis import (
    validate_data,
    clean_employee_data,
    get_employee_count,
    get_average_salary,
    get_highest_salary,
    get_lowest_salary,
    get_total_salary,
    get_department_distribution,
    get_department_average_salary,
    get_department_salary_analysis,
    get_gender_distribution,
    get_missing_values,
    get_total_missing_values
)

# Read employee CSV
df = pd.read_csv("employee_data.csv")

# Validate uploaded data
is_valid, message = validate_data(df)

print("Validation:", message)

if is_valid:

    # Clean employee data
    df = clean_employee_data(df)

    print("\n--- EMPLOYEE SUMMARY ---")

    print("Total Employees:", get_employee_count(df))
    print("Average Salary:", get_average_salary(df))
    print("Highest Salary:", get_highest_salary(df))
    print("Lowest Salary:", get_lowest_salary(df))
    print("Total Salary:", get_total_salary(df))

    print("\n--- DEPARTMENT DISTRIBUTION ---")
    print(get_department_distribution(df))

    print("\n--- DEPARTMENT AVERAGE SALARY ---")
    print(get_department_average_salary(df))

    print("\n--- DEPARTMENT SALARY ANALYSIS ---")
    print(get_department_salary_analysis(df))

    print("\n--- GENDER DISTRIBUTION ---")
    print(get_gender_distribution(df))

    print("\n--- MISSING VALUES ---")
    print(get_missing_values(df))

    print("\nTotal Missing Values:", get_total_missing_values(df))
