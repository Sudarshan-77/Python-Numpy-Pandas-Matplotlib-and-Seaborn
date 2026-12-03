import matplotlib.pyplot as plt 
import squarify as s


CATEGORY=['Electronics','Fashion Wear','Clothing','Fooding']
SIZES= [10000,20000,15000,50000]

s.plot(sizes=SIZES,label=CATEGORY)
plt.show()