import pandas as pd
from test_automation_framework.utility.read_db_library import read_db
from test_automation_framework.utility.read_file_library import read_file

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

test_cases = pd.read_excel("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\test_automation_framework\\config\\test_cases.xlsx")


print("Execution indicator = Y records")
test_cases_e = test_cases.query(" execution_ind == 'Y' ")


for index, row in test_cases_e.iterrows():

    if row['source_type'] == 'DATABASE':
        source = read_db(database_type= row['database_type'],query = row['source_query'])
    else:
        source = read_file(file_path = row['source_path'] ,
                           file_type = row['source_type'],
                           user_sep = row['file_separator'],
                           user_header = int(row['file_header'])
                           )


    if row['target_type'] == 'DATABASE':
        target = read_db(database_type= row['database_type'],query = row['target_query'])
    else:
        target = read_file(file_path=row['target_path'],
                           file_type=row['target_type'],
                           user_sep=row['file_separator'],
                           user_header=int(row['file_header'])
                           )

    print("="*100)
    print(source)
    print("="*100)
    print(target)

