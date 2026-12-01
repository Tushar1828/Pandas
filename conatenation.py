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
df_Region = pd.DataFrame({
    'CustomerID':[1,2],
    'Name':['Gopal','Raju']
})
# region2
df_Region = pd.DataFrame({
    'CustomerID':[3,4],
    'Name':['Golu','Molu']
})