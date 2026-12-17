import pandas as pd

# df = pd.read_csv(
#     "data.csv",
#     sep=";",                          # Custom delimiter (e.g., semicolon instead of comma)
#     usecols=["id", "name", "date"],   # Load only specific columns
#     index_col="id",                   # Set a column as the DataFrame index
#     dtype={"name": "string"},         # Enforce specific data types
#     parse_dates=["date"],             # Parse date columns automatically
#     na_values=["N/A", "Unknown", "-"],# Treat custom strings as NaN
#     skiprows=1,                       # Skip initial junk rows
#     nrows=500,                        # Read only the first 500 rows
#     encoding="utf-8"                  # Specify file encoding
# )

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
dfcsv = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\customers-10000.csv",
                    nrows=100,
                    parse_dates=["Subscription Date"],
                    date_format={"Subscription Date" : "%y-%m/%d"},
                    index_col=["Customer Id"],
                    skiprows=[4,6,8],

                    )

dfcsv["Subscription Date"] = dfcsv["Subscription Date"].dt.strftime("%d%m%Y")
print(dfcsv)