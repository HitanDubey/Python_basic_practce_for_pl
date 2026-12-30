import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
data =  {'data':[11,22,33,44,55,66,77],'price':[np.nan,2300,3200,4300,5522,9658,6985]}
df = pd.DataFrame(data)
# print(df['data'].isnull())
# print(df['data'].fillna(1))
# data2 =  {'data':[11,np.nan,33,np.nan,55,66]}
# df1 = pd.DataFrame(data)
df = df.fillna(df.data.mean())
# print(df)
col = ['price']
df = df[col]
print(df)