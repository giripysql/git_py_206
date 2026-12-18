import pandas as pd

pd.set_option("display.max_rows", None)       # Show all rows
pd.set_option("display.max_columns", None)    # Show all columns
pd.set_option("display.width", None)          # Prevent wrapping onto new lines
pd.set_option("display.max_colwidth", None)

# emp = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\employees.csv")
# print(emp)
#
# print("$"*150)
#
schema_dept = {
    "dept_id" : "category",      # Keeps leading zeros (e.g., "00123") or use "Int64" for nullable integers
    "dept_name": "category",
    "city": "category",
   "budget": "float64",      # Use "Int64" if salaries are whole numbers and may contain blanks
}


dept = pd.read_csv(
    r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\departments.csv",
    dtype=schema_dept,)
# print(dept)

schema = {
    "emp_id": "string",       # Keeps leading zeros (e.g., "00123") or use "Int64" for nullable integers
    "name": "string",
    "dept_id": "category", # Saves memory for repeated text values
    "city": "category",
    "salary": "float64",      # Use "Int64" if salaries are whole numbers and may contain blanks
}

emp = pd.read_csv(
    r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\employees.csv",
    dtype=schema,
    # parse_dates=["join_date"],
    # dayfirst = False            # Helpful for DD-MM-YYYY or DD/MM/YYYY formats
)

print(emp)
print("#"*100)
emp.info()

print("#"*100)

dept.info()

print("#"*100)

empdept = emp.merge(
                    dept, on = "dept_id", how = "outer",suffixes = ("_emp", "_dept"),
indicator = True
)


# remote_employees = empdept[
#     (empdept["city_emp"].astype(str) != empdept["city_dept"].astype(str))
#     & empdept["city_dept"].notna()
# ]

# print("remote employees are : ")
# print(remote_employees[["emp_id", "name", "dept_name", "city_emp", "city_dept"]].reset_index(drop=True))

# print(remote_employees.reset_index(drop=True))

#
# missing_dept_emp = (
#     empdept.query("emp_id.isna()" or "dept_name.isna()")
#     [["dept_id", "dept_name", "city_dept", "budget","emp_id","name","city_emp","salary"]]
#     .reset_index(drop=True)
# )
#
# # Optional: Start row numbers at 1
# missing_dept_emp.index = missing_dept_emp.index + 1
#
# print(missing_dept_emp)
#


unmatched = (
    empdept.query("_merge != 'both'")
    .reset_index(drop=True)
)

# Optional: Start row numbers at 1
unmatched.index = unmatched.index + 1

print(unmatched)