import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
df = pd.read_csv(r"C:\Users\ADMIN\PycharmProjects\git_py_206\pandas_read_csv\csvfile\annual-balance-sheets-2007-2025-provisional.csv",index_col=["Values","Period"])
print(df)

print(df.groupby("Inst_sector_code"))