import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    "Year": [2010, 2012, 2014, 2016, 2018, 2020],
    "Product_A": [12000, 18000, 9000, 15000, 22000, 30000],
    "Product_B": [8000, 12000, 6000, 10000, 18000, 20000]
})

fig,ax1=plt.subplots(figsize=(9, 5))
ax1.plot(data['Year'], data['Product_A'], marker='o', label='Product_A')

ax2=ax1.twinx()
ax2.plot(data['Year'], data['Product_B'], marker='s', label='Product_B')
plt.title('Sales by Product')
plt.xlabel('Year')
plt.ylabel('Sales Amount')
plt.xticks(data['Year'])
plt.legend()
plt.grid(True)
plt.show()