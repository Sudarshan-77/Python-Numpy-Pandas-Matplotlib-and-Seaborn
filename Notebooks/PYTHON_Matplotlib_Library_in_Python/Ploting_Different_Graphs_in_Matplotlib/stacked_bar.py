
# import pandas as pd
# import matplotlib.pyplot as plt

# # data = pd.DataFrame({
# #     "Product": ['Rice', 'Oil', 'Sugar'],
# #     "Online":  [200, 120, 100],
# #     "Store":   [300, 200, 160]
# # })

# # # Create stacked bar chart
# # plt.bar(data['Product'], data['Online'], label='Online')
# # plt.bar(
# #     data['Product'],
# #     data['Store'],
# #     bottom=data['Online'],
# #     label='Store'
# # )

# # # Add labels and title
# # plt.title('Stacked Bar Chart: Sales by Product')
# # plt.xlabel('Product')
# # plt.ylabel('Sales')
# # plt.legend()

# # plt.show()

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Country": ['India', 'China', 'Usa', 'Indonesia', 'Brazil'],
#     "Young": [600, 400, 300, 350, 200],
#     "Child": [400, 500, 300, 200, 300],
#     "Old": [500, 400, 300, 400, 500]
# }

# df = pd.DataFrame(data)

# # Add Young and Child populations
# Bronze_ = np.add(df['Young'], df['Child'])

# plt.bar(df['Country'], df['Young'], label='Young Population')

# plt.bar(
#     df['Country'], df['Child'],
#     bottom=df['Young'],
#     label='Child Population'
# )

# plt.bar(
#     df['Country'], df['Old'],
#     bottom=Bronze_,
#     label='Old Population'
# )

# plt.legend()
# plt.show()


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

# df=pd.DataFrame(
#     {
#         'Date':[2010,2012,2014,2016,2018,2020,2022,2024,2026],
#         'Product_A':[4000,5000,1000,6000,10000,8000,6736,8375,8937],
#         'Product_B':[6000,7000,4500,5000,7600,1000,10000,5700,8900],
#         'Product_C':[10000,30000,40000,1000,5000,6000,8000,10000,1000]

#     }
# )
# Product_A_B=np.add(df['Product_A'],df['Product_B'])
# bar_plot1=plt.bar(df['Date'],df['Product_A'],label='Product_A')
# plt.bar_label(bar_plot1)
# bar_plot2=plt.bar(df['Date'],df['Product_B'], bottom=df['Product_A'],label='Product_B')
# plt.bar_label(bar_plot2)

# bar_plot3=plt.bar(df['Date'],df['Product_C'],bottom=Product_A_B,label='Product_C')
# plt.legend()
# plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
df = pd.DataFrame({
    'Region': [
        'Kathmandu', 'Kathmandu', 'Kathmandu',
        'Pokhara', 'Pokhara', 'Pokhara',
        'Birgunj', 'Birgunj', 'Birgunj',
        'Chitwan', 'Chitwan', 'Chitwan'
    ],
    'Category': [
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture'
    ],
    'Sales': [
        50000, 30000, 20000,
        40000, 25000, 15000,
        35000, 20000, 25000,
        45000, 35000, 18000
    ]
})

# Create Crosstab
cross_tab = pd.crosstab(
     df['Category'],
    df['Region'],

)

print(cross_tab)

# Plot Stacked Bar Chart
a=cross_tab.plot(
    kind='bar',
    stacked=True,
    figsize=(9, 5)
)


plt.title('Sales by Region and Category')
plt.xlabel('Region')
plt.ylabel('Total Sales (NPR)')
plt.legend(title='Category')
plt.tight_layout()
plt.show()
