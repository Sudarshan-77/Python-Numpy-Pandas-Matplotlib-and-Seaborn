# Here are 3 beginner-level practice questions for `groupby()` + `map()` in Pandas. One important point: `map()` is usually used to replace or convert values in a column, while `groupby()` groups rows for calculations. These questions practice both concepts together.

# ## Dataset

# Copy and run this in Jupyter Notebook:

# ```
import pandas as pd
data = {    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales'],  
          'Employee': ['Ram', 'Sita', 'Hari', 'Gita', 'Rita', 'Mina'],  
              'Salary': [50000, 60000, 40000, 45000, 35000, 50000],  
                  'Grade': ['A', 'B', 'C', 'A', 'B', 'C']}
df = pd.DataFrame(data)
# print(df)
# ```
# df['Performace']=df['Grade'].map({'A':'Excellent','B':'Good','C':'Average'})
# print(df)

# ## Q1. Map grades to performance

# Create a new column called `Performance` using `map()`.

# - A → Excellent
# - B → Good
# - C → Average

# Expected columns: `Employee`, `Grade`, `Performance`

# ## Q2. Group by department and map department names

# Create a dictionary to convert department codes into full names:

# - IT → Information Technology
# - HR → Human Resources
# - Sales → Sales Department

# df['Department_Name']=df['Department'].map({'IT':'Information Technology','HR':'Human Resources','Sales':'Sales Department'})
# print(df)

# Create a new column called `Department_Name` using `map()`.

# Then use `groupby()` to calculate the total salary for each `Department_Name`.

# ## Q3. Map salary categories and group them

# Create a dictionary to map salary categories:

# - `Low` → salaries below 40,000
# - `Medium` → salaries from 40,000 to 50,000 inclusive
# - `High` → salaries above 50,000





# Create a new column called `Salary_Category`, then use `groupby()` to count employees in each category.

# Hint: For Q3, use `map()` with a dictionary only if you first create a column containing the category labels. You can use `apply()` or `np.select()` to assign categories based on salary conditions.

# Try Q1 first.