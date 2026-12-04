
import pandas as pd
import numpy as np

#module it is imported using utils.analysis alog with function
# Validate required CSV columns
#contains actual employee data processing and calculation funtions.its functions are separated in app.py
def validate_data(df):

    required_columns = [
        "employee_id",
        "name",
        "age",
        "gender",
        "department",
        "designation",
        "salary",
        "experience"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        return False, f"Missing columns: {', '.join(missing_columns)}"

    return True, "Data validation successful"


# Clean employee data
def clean_employee_data(df):

    df = df.copy()

    numeric_columns = ["age", "salary", "experience"]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.dropna(
        subset=["employee_id", "name", "department"]
    )

    return df


# Total employee count
def get_employee_count(df):
    return len(df)


# Average salary
def get_average_salary(df):
    return df["salary"].mean()


# Highest salary
def get_highest_salary(df):
    return df["salary"].max()


# Lowest salary
def get_lowest_salary(df):
    return df["salary"].min()


# Total salary expenditure
def get_total_salary(df):
    return np.sum(df["salary"])


# Department employee distribution
def get_department_distribution(df):
    return df["department"].value_counts()


# Average salary by department
def get_department_average_salary(df):
    return df.groupby("department")["salary"].mean()


# Department salary statistics
def get_department_salary_analysis(df):

    return df.groupby("department")["salary"].agg(
        ["count", "mean", "min", "max", "sum"]
    )


# Gender distribution
def get_gender_distribution(df):
    return df["gender"].value_counts()


# Missing values by column
def get_missing_values(df):
    return df.isnull().sum()


# Total missing values
def get_total_missing_values(df):
    return df.isnull().sum().sum()
