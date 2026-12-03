import pandas as pd 

data= [
    ['E01','Sudarshan Chaudhary'],
    ['E02','Ram Dev Shah Lahera'],
    ['E03','Vidhant Tharu'],
    ['E04','Kishor Khanal'],
    ['E05','Priyanshu sharma']
]

df_1=pd.DataFrame(data,columns=['EmployeeID','Name'])
print(df_1)


df_2=pd.DataFrame({
    'EmployeeID':['E01','E02','E05','E10'],
    'Salary':[56000,70000,80000,90000]
})
print(df_2)

new_table=pd.merge(df_1,df_2,on='EmployeeID',how='left')
print(new_table)