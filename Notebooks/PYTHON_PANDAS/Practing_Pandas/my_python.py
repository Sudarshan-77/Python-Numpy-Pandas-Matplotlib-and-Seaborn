import pandas as pd
name= {
    "Name":["Sudarshan Chaudhary","Ram Dev Shah Lahera","Aashutosh Chaudhary"],
    "Salary":[50000,60000,70000]
}
df=pd.DataFrame(name)
some=df['Salary']>50000
print(some)