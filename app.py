# csv files are uploaded here and view employee statistics ,department,analysis and charts


import streamlit as st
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




st.set_page_config(
    page_title="Employee Data Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Employee Data Analytics Dashboard")

st.write(
    "Upload an employee CSV file to analyze "
    "employee records, salaries and departments."
)

uploaded_file = st.file_uploader(
    "Upload Employee CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        is_valid, message = validate_data(df)

        if not is_valid:
            st.error(message)

        else:
            df = clean_employee_data(df)

            if df.empty:
                st.warning("No valid employee records found.")

            else:

                st.success("Employee data uploaded successfully!")

           
                st.header("Employee Summary")

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Total Employees",
                    get_employee_count(df)
                )

                col2.metric(
                    "Average Salary",
                    f"₹{get_average_salary(df):,.2f}"
                )

                col3.metric(
                    "Highest Salary",
                    f"₹{get_highest_salary(df):,.2f}"
                )

                col4.metric(
                    "Lowest Salary",
                    f"₹{get_lowest_salary(df):,.2f}"
                )

                st.metric(
                    "Total Salary Expenditure",
                    f"₹{get_total_salary(df):,.2f}"
                )

             
                st.header("Department Analysis")

                department_data = get_department_distribution(df)

                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("Employee Distribution")
                    st.bar_chart(department_data)

                with col2:
                    st.subheader("Average Salary by Department")
                    st.bar_chart(
                        get_department_average_salary(df)
                    )

                st.subheader("Department Salary Statistics")

                st.dataframe(
                    get_department_salary_analysis(df),
                    use_container_width=True
                )

             
                st.header("Gender Distribution")

                st.bar_chart(
                    get_gender_distribution(df)
                )

                st.header("Employee Records")

                departments = ["All"] + sorted(
                    df["department"].dropna().unique().tolist()
                )

                selected_department = st.selectbox(
                    "Filter by Department",
                    departments
                )

                if selected_department == "All":
                    filtered_df = df
                else:
                    filtered_df = df[
                        df["department"] == selected_department
                    ]

                st.dataframe(
                    filtered_df,
                    use_container_width=True
                )


                st.header("Data Quality Report")

                st.metric(
                    "Total Missing Values",
                    get_total_missing_values(df)
                )

                st.dataframe(
                    get_missing_values(df).to_frame(
                        name="Missing Values"
                    ),
                    use_container_width=True
                )

                # ---------------------------------
                # DOWNLOAD CLEANED DATA
                # ---------------------------------

                csv_data = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="Download Cleaned Employee Data",
                    data=csv_data,
                    file_name="cleaned_employee_data.csv",
                    mime="text/csv"
                )

    except Exception as error:
        st.error(f"Unable to process CSV file: {error}")


else:
    st.info("Please upload an employee CSV file to get started.")
