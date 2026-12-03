# Sure. Here are **5 intermediate questions for `pivot()`** and **5 intermediate questions for `melt()`**. These are practice questions only, so I’m not including solutions.

# ### Dataset

# Use this dataset for all 10 questions:

# ```python
import pandas as pd

# data = {
#     'Date': ['Jan', 'Jan', 'Feb', 'Feb', 'Mar', 'Mar'],
#     'City': ['Kathmandu', 'Pokhara', 'Kathmandu', 'Pokhara', 'Kathmandu', 'Pokhara'],
#     'Category': ['Laptop', 'Laptop', 'Mobile', 'Mobile', 'Laptop', 'Mobile'],
#     'Sales': [120000, 90000, 80000, 70000, 150000, 95000],
#     'Quantity': [5, 4, 8, 7, 6, 9]
# }

# df = pd.DataFrame(data)
# print(df)
# ```

# ## 🔵 5 `pivot()` questions

# ### Q1. Sales by City and Category
# Use `pivot()` to create a table where:

# - Rows → `City`
# - Columns → `Category`
# - Values → `Sales`
# new_table=df.pivot_table(index='City',columns='Category',values='Sales')
# print(new_table)

# ---

# ### Q2. Quantity by Date and City
# Use `pivot()` to display:
# - Rows → `Date`
# - Columns → `City`
# - Values → `Quantity`
# new_table1=df.pivot_table(index='Date',columns='City',values='Quantity')
# print(new_table1)


# ---

# ### Q3. Sales by Date and Category
# Create a pivot table with:
# - Rows → `Date`
# - Columns → `Category`
# - Values → `Sales`
# new_table2=df.pivot_table(index='Date',columns='Category',values='Sales')
# print(new_table2)

# ---

# ### Q4. Quantity by City and Date
# Create a pivot table where:

# - Rows → `City`
# - Columns → `Date`
# - Values → `Quantity`
# new_table2=df.pivot_table(index='City',columns='Date',values='Quantity')
# print(new_table2)

# Then identify which city had the highest quantity in each month.

# ---

# ### Q5. Sales and Quantity by City
# Use `pivot()` to reshape the data so that you can analyze **Sales and Quantity for each City**.
# **Hint:** Think about whether `pivot()` can directly handle multiple value columns in your particular structure.
# new_table3=df.pivot_table(index='City',columns='Sales',values='Quantity',aggfunc='sum')
# print(new_table3)


# ---
# # 🟢 5 `melt()` questions
# For `melt()`, use this new DataFrame:
# ```python```
data2 = {
    'City': ['Kathmandu', 'Pokhara', 'Lalitpur'],
    'January': [120000, 90000, 80000],
    'February': [150000, 100000, 85000],
    'March': [180000, 110000, 95000]
}
sales_df = pd.DataFrame(data2)
new_table3=pd.melt(sales_df,id_vars='City',value_vars=['January','February','March'],var_name='Month',value_name='Sales')
print(new_table3)
# sales_df
# ```

# ### Q6. Convert months into rows

# Use `melt()` to convert:

# ```text
# January
# February
# March
# ```

# from columns into rows.

# Keep `City` as the identifier column.

# Expected columns:

# ```text
# City | Month | Sales
# ```
# ---



# ### Q7. Rename the value column

# Using `melt()`, convert the monthly sales columns into rows and name the resulting columns:

# ```text
# City | Month | Revenue
# ```


# ---

# ### Q8. Keep City as identifier

# Use `melt()` so that:

# - `City` remains unchanged.
# - `January`, `February`, and `March` become values in a `Month` column.
# - Their sales values become a `Revenue` column.

# ---

# ### Q9. Melt selected columns

# Suppose you only want to convert **January and February** into rows while keeping March as a separate column.

# Use `melt()` to achieve this.

# **Hint:** Use `id_vars` and `value_vars`.

# ---

# ### Q10. Melt and analyze

# Use `melt()` to convert the monthly sales data into a long-format DataFrame.

# Then:

# 1. Find the total sales for each month.
# 2. Find the city with the highest sales in each month.

# **Concepts:** `melt()` + `groupby()` + aggregation.

# ---

# ### Easy way to remember

# **`pivot()` → rows become columns**

# ```text
# Long → Wide
# ```

# **`melt()` → columns become rows**

# ```text
# Wide → Long
# ```

# So you can think:

# > **Pivot = spread the data out**  
# > **Melt = melt the columns down into rows**