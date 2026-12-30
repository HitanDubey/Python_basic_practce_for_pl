# Your code goes here. Create a dataframe matching the above diagram and assign it to the variable fruits.
import pandas as pd
fruits = {'apples':[21],'bananans':[21]}
pp = pd.Index(['a'],name='My_index')
# df = pd.DataFrame(fruits,index=['a','b'])
df = pd.DataFrame(fruits,index=pp)
print(df)