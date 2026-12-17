import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# df = pd.read_parquet(
#     r"C:\Users\ADMIN\PycharmProjects\git_py_206\data\customers.parquet",
#     engine="pyarrow",
#     columns=["Customer Id", "First Name", "Country", "Subscription Date"],
#     filters=[("Country", "==", "India")],
#     dtype_backend="pyarrow",
#     use_nullable_dtypes=True
# )

dfpar = pd.read_parquet(r"C:\Users\ADMIN\PycharmProjects\git_py_206\dir_parquet\bank_failures.parquet",
                        filters = [("State", "==" ,"Missouri")],
                        engine = "pyarrow")
print(dfpar)