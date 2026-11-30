#pd.merge(df1, df2, on="Column_Name, how="type of join")
import pandas as pd

#customer datarame
df_cutomer = pd.DataFrame({
     'CustomerID': [1,2,3],
     'Name': ['Ramesh','Suresh','kalpesh']

})

#order dataframe
df_orders = pd.DataFrame({
    'customerID':[1,2,4],
    'OrderAmount':[250,350,450]
})
    