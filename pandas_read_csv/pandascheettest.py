import  pandas as pd
from pyarrow import dense_union


pd.set_option("display.max_rows", None)       # Show all rows
pd.set_option("display.max_columns", None)    # Show all columns
pd.set_option("display.width", None)          # Prevent wrapping onto new lines
pd.set_option("display.max_colwidth", None)

#
# df = pd.DataFrame(
#     {"a":[111
#         ,22,13],
#      "b":[4,12,6],
#      "c":[7,8,9]},
#     index = [1,2,3]
#
# )
#
# print(df)
#
# pd.melt(df)
# srt_df = df.sort_values( by =["a","b"])
#
# print(srt_df)
#
# srt_df = srt_df.rename(columns = {"a" : "age"})
#
# print(srt_df)
#
# srt_df = srt_df.reset_index()
#
# print(srt_df)
#
# srt_df = srt_df.drop(columns = ["index"])
# print(srt_df)
#
# srt_df = srt_df.drop(columns = ["b"])
#
# print(srt_df)

import pandas as pd

# 1. Define column data types (excluding dates)
schema = {
    "emp_id": "string",       # Keeps leading zeros (e.g., "00123") or use "Int64" for nullable integers
    "name": "string",
    "department": "category", # Saves memory for repeated text values
    "city": "category",
    "salary": "float64",      # Use "Int64" if salaries are whole numbers and may contain blanks
}

# 2. Load CSV with the schema and parse date columns
df = pd.read_csv(
    r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\pds.csv",
    dtype=schema,
    parse_dates=["join_date"],
    dayfirst = False            # Helpful for DD-MM-YYYY or DD/MM/YYYY formats
)

print(df.dtypes)

#
# # df = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\pds.csv")
# df1= pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\pds2.csv")
#
# # diff_df = df.compare(df1)
# # print(diff_df)
#
# # print(df.sample(n=2 , random_state=11))
#
# print(df.columns.tolist())
# # print(df.nlargest(n=5,columns=['salary']))
# # print("#"*100)
# # print(df.nsmallest(n=9,columns=['salary']))
# # print("#"*100)
# #
# # print(df.head(10))
# #
# # print("#"*100)
# #
# # print(df.tail(60))
#
# # print(df.iloc[10:20])
# # print("@"*100)
# #
# # print(df.iloc[:,[0,2,4]].head(5))
# # print("@"*100)
# # print(df.iloc[:,2:4])
# #
# # print("@"*100)
# # print(df.loc[df["salary"] > 60000 , ["city","salary","emp_id","name"]])
#
# #print(df.iat[60,4])
# #
# # print(df.at[40,"salary"])
# # print("Salary based on city and department"*2)
# # print(df.groupby( level=2)["salary"].sum())
# # df["dept_rank"] = df.groupby(by = "department")["salary"].rank(ascending = False).astype(int)
# #
# # df_sorted = df.sort_values(by=["department", "dept_rank"], ascending=[True, True])
# # print(df_sorted)
# # df["join_date"] = pd.to_datetime(df["join_date"])
# # print(df.dtypes)
# #
# # df["join_date"] = pd.to_datetime(df["join_date"], dayfirst=True, errors="coerce")
# #
# # print(df.to_string(formatters={"join_date": lambda x: x.strftime("%Y-%m-%d %H:%M:%S") if pd.notnull(x) else "NaT"}))
#
#
# # Combine two columns: "Alice - IT"
# df["name_dept"] = df["name"].str.cat(df["department"], sep=" - ")
#
# # Combine three columns: "Alice | IT | Mumbai"
# df["summary"] = df["name"].str.cat([df["department"], df["city"]], sep=" | ")
# print(df[["name", "department", "city", "summary","name_dept"]])
#
# sumn1 = df["summary"].str.partition("|")
#
# print(sumn1)
# #
# # print(df.head())
# # print("#"*100)
# # dup_df = df.drop_duplicates()
# # print(dup_df)
# # print("#"*100)
# # # diff_df = df.compare(dup_df)
# # # print(diff_df)
# #
# # # diff_full = df.compare(dup_df, keep_shape=True, keep_equal=False)
# # print("#"*100)
# # diff_rows = pd.merge(df, dup_df, how='outer', indicator=True)
# # diff_rows = diff_rows[diff_rows['_merge'] != 'both']
# #
# # print(diff_rows)
# # print("#"*100)
# # #
# # # print(id(df),id(dup_df))
# # #
# # # print(df.shape == dup_df.shape)
# # #
# # #
# # #
# # # print(df)
# # # print(dup_df)