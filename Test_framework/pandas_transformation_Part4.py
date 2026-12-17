# import pandas as pd
#
# data = {
#     "emp_id": [101, 102, 103, 104, 105, 106, 107, 108,101],
#     "emp_name": ["Ravi", "John", "Priya", "David",
#                  "Anita", "Mike", "Sneha", "Rahul","Ravi"],
#     "dept": ["IT", "HR", "IT", "Finance",
#              "HR", "IT", "Finance", "HR","IT"],
#     "city": ["Bangalore", "Chennai", "Bangalore",
#              "Hyderabad", "Chennai", "Hyderabad",
#              "Bangalore", "Bangalore","Bangalore"],
#     "salary": [50000, 30000, 60000, 70000,
#                40000, 80000, 90000, 35000,50000],
#     "experience": [3, 2, 5, 7, 4, 8, 9, 3,3]
# }
#
# df = pd.DataFrame(data)
# print(df)
#
# print(df.groupby("city")["salary"].agg("mean",'min'))
#
# # print(df.value_counts())
# # print("="*100)
# # print(df['dept'].nunique())
# # print(df['city'].nunique())
# # print(df[['dept','salary']].nunique())
# # print("="*100)
# # print(df.describe(include='all'))
# # print("="*100)
# # print("="*100)
# #
# # print(df.info())
#
#
# print(df.groupby("city")["salary"].agg(a = "mean",b ='min', c= 'max'))
#
# # select col1, col2, .. coln , count(*) from df group by col1, col2, .. coln
#
# df.groupby("city")['salary'].min()
#
# print(df.groupby("city").agg({
#     "salary": ["mean", "min", "max", 'count'],
#     "experience": ["mean", "max",'sum']
# }))


import pandas as pd
import numpy as np

# data = {
#     "name": ["Ravi", "Priya", "John", "David", "Anita"],
#     "age": [25, None, 30, 35, None],
#     "salary": [50000, 60000, np.nan, 80000, 70000],
#     "city": ["Bangalore", None, "Chennai", "Hyderabad", None]
# }
#
# df = pd.DataFrame(data)
# print(df)

data = {
    "emp_id": [101, 102, 103, 104, 105, 106, 107, 108,101],
    "emp_name": ["Ravi", "John", "Priya", "David",
                 "Anita", "Mike", "Sneha", "Rahul","Ravi"],
    "dept": ["IT", "HR", "IT", "Finance",
             "HR", "IT", "Finance", "HR","IT"],
    "city": ["Bangalore", "Chennai", "Bangalore",
             "Hyderabad", "Chennai", "Hyderabad",
             "Bangalore", "Bangalore","Bangalore"],
    "salary": [50000, 30000, 60000, 70000,
               40000, 80000, 90000, 35000,50000],
    "experience": [3, 2, 5, 7, 4, 8, 9, 3,3]
}

df = pd.DataFrame(data)
print(df)
print("+"*100)
print(df.groupby('emp_id').size())
print(df.groupby('emp_id').size().reset_index(name='count').query('count>1'))
print("+"*100)
# print(df[['emp_id','salary']].groupby('emp_id').count())
# print("+"*100)

# print(df.dropna(subset=['salary']))
#
# print("="*100)
# df.fillna(0)
# print(df.fillna({'salary': 9999, 'city':'unkwn', 'age':df['age'].mean()}))