
import pandas as pd

# Dataset
data = {
    'Name': ['Ram', 'Sita', 'Hari', 'Amit', 'Anita',
             'Ravi', 'Gita', 'John', 'Sara', 'Mike'],
    'Department': ['IT', 'IT', 'IT', 'HR', 'HR',
                   'Sales', 'Sales', 'Finance', 'Finance', 'Finance'],
    'Salary': [40000, 50000, 45000, 35000, 38000,
               30000, 32000, 55000, 60000, 45000],
    'Age': [25, 30, 28, 24, 27, 26, 29, 35, 32, 31],
    'Experience': [2, 5, 4, 1, 3, 2, 4, 8, 7, 5]
}

df = pd.DataFrame(data)

# print("EMPLOYEE DATASET")
# print(df)


# ==========================================
# BEGINNER LEVEL
# ==========================================

# Q1. Display departments having more than 2 employees.
# df.groupby('Department').filter(lambda group:len(group)>3)
# print(df)




# Q2. Display departments having at least 3 employees.



# Q3. Display departments whose average salary is above 40000.
# a=df.groupby('Department').filter(lambda x: x['Salary'].mean()>50000)
# print(a)


# ==========================================
# INTERMEDIATE LEVEL
# ==========================================

# Q4. Display departments where the maximum salary
# is at least 50000.
# a= df.groupby('Department').filter(lambda x:x['Salary'].max()>=50000)
# print(a)


# Q5. Display departments where total salary exceeds 100000.
# b= df.groupby('Department').filter(lambda x:x['Salary'].sum()>100000)
# print(b)

# Q6. Display departments where average experience
# is at least 4 years.


# Q7. Display departments where every employee earns
# more than 30000.
# c=df.groupby('Department').filter(lambda x:x['Salary'].mean()>30000)
# print(c)


# ==========================================
# ADVANCED LEVEL
# ==========================================

 
# a = df.groupby('Department').filter(
#     lambda x: len(x) >= 2 and x['Salary'].mean() > 40000
# )

# print(a)


# Q9. Display departments where the salary range
# (maximum salary - minimum salary) exceeds 15000.

# b= df.groupby('Department').filter(lambda x:(x['Salary'].max()-x['Salary'].min())<15000)
# print(b)


# Q10. Display departments having at least 2 employees
# with 4 or more years of experience.
c= df.groupby('Department').filter(lambda x:x['Experience'].sum()<=2)
print(c)