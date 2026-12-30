import matplotlib.pyplot as plt
import pandas as pd
data =  {'data':[11,22,33,44,55,66],'name':['s','y','p','q','f','s']}
pp = pd.Index(['r','p','c','g','j','l'],name = 'my_index')
df = pd.DataFrame(data,index = pp)
print(df)
x = df['data'].quantile(0.25)
print(x)