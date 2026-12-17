import pandas as pd
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=retaildbadmin.database.windows.net;"
    "DATABASE=free-sql-db-0509373;"
    "UID=octadmin;"
    "PWD=Dharmavaram1@;"
)

df = pd.read_sql("SELECT  * FROM [dbo].[EMP]", conn)

print(df)
