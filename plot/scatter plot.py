import pandas as pd
import matplotlib.pyplot as plt
data = {'cat':[23,21,34,54,89],'val':[12,14,16,19,20]}
df = pd.DataFrame(data,index=('a','b','c','d','e'))
print(df)
x = df['cat']
y = df['val']
plt.scatter(x,y,color='red',marker='+')
plt.xlabel('X-Axis')
plt.ylabel('Y-Axis')
plt.show()