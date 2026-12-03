import pandas as pd 
import matplotlib.pyplot as plt 
df=pd.DataFrame({
    'country':['India','China','USA','Indonesia','Brazil'],
    'Populations':[800000,500000,200000,450000,100000]
})

bar=plt.bar(df['country'],df['Populations'])
plt.bar_label(bar)
plt.show()