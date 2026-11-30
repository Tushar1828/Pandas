#pd.merge(df1, df2, on="Column_Name, how="type of join")
import pandas as pd

#customer datarame
df_customers = pd.DataFrame({
     'CustomerID': [1,2,3],
     'Name': ['Ramesh','Suresh','kalpesh']

})

#order dataframe
df_orders = pd.DataFrame({
    'customerID':[1,2,4],
    'OrderAmount':[250,350,450]
})
#merge
df_merge = pd.merge(df_customers, df_orders, on="customerID", how="inner")  
print('inner join')
print(df_merge)  