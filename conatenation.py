"""
vertically (row-wise)
horizontally (column wise)

pd.concate([df1, df2]), axis=0, ignore_index=True)
[df1, df2] =
axis = 0
"""
#vertically
import pandas as pd

#region1
df_Region1 = pd.DataFrame({
     'CustomerID':[1,2]0,# region2
df_Region2 = pd.DataFrame({
    'CustomerID':[3,4],
    'Name':['Golu','Molu']
})
    'Name':['Gopal','Raju']
})


#concatenate vertically
df_concat = pd.concat([df_Region1, df_Region2], ignore_index=True)
print(df_concat)