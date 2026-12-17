import pandas as pd

pd.set_option("display.max_rows", None)       # Show all rows
pd.set_option("display.max_columns", None)    # Show all columns
pd.set_option("display.width", None)          # Prevent wrapping onto new lines
pd.set_option("display.max_colwidth", None)

emp = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\employees.csv")
print(emp)

print("$"*150)

dept = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\departments.csv")
print(dept)

