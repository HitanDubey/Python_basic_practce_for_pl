import pandas as pd
import numpy as np
data =  {'name':['v','g','u','r','p'],'cal':[np.nan,32,45,np.nan,78],'tota':[75,np.nan,64,np.nan,34]}
df = pd.DataFrame(data)
print(df)
k = df.pivot(index='name',columns="cal",values='tota')
k = df.interpolate()
print(df.fillna(k))