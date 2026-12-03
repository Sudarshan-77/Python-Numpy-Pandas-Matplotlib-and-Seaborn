import pandas as pd 
import matplotlib.pyplot as plt 
import pandas as pd
import matplotlib.pyplot as plt

# data = pd.DataFrame({
#     "Year": ['2010', '2012', '2014', '2016', '2018', '2020'],
#     "Sales_Amount": [20000, 30000, 15000, 25000, 40000, 50000]
# })
# data['Year'] = data['Year'].astype(int)

# plt.stackplot(data['Year'], data['Sales_Amount'], labels=['Sales_Amount'])
# plt.legend(loc='upper left')
# plt.title('Sales Amount by Year')
# plt.xlabel('Year')
# plt.ylabel('Sales Amount')
# plt.xticks(data['Year'])
# plt.show()


import matplotlib.pyplot as plt

# Dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

product_A = [10, 15, 20, 25, 30, 35]
product_B = [15, 20, 25, 20, 25, 30]
product_C = [5, 10, 15, 20, 15, 25]

# Create stacked area chart
plt.stackplot(
    months,
    product_A,
    product_B,
    product_C,
    labels=['Product A', 'Product B', 'Product C'],
    alpha=0.7
)

# Add chart details
plt.title('Monthly Sales by Product')
plt.xlabel('Month')
plt.ylabel('Sales (in thousands)')
plt.legend(loc='upper left')
plt.grid(axis='y', alpha=0.3)

plt.show()
