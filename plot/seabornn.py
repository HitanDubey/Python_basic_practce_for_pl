import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
data =  {'name':['v','g','u','r','p'],'cal':[12,32,45,65,78],'tota':[75,34,64,98,34]}
df = pd.DataFrame(data)
sns.boxenplot(data=df,x='cal',y='tota')
plt.title("seaborn plot")
plt.show()