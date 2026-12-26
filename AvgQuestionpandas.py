import pandas as pd

data = {
    'Name': ['Amit', 'Rohit', 'Priya', 'Neha', 'Rahul',
             'Sneha', 'Karan', 'Anjali'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR',
                   'IT', 'Finance', 'IT'],
    'Salary': [45000, 35000, 60000, 50000, 40000,
               70000, 55000, 65000],
    'Experience': [2, 3, 5, 4, 2, 7, 6, 5],
    'City': ['Delhi', 'Mumbai', 'Delhi', 'Pune',
             'Mumbai', 'Delhi', 'Pune', 'Delhi']
}
df = pd.DataFrame(data)

print(df)

# average salary department-wise.
# result = df.groupby('Department')['Salary'].mean()
# print(result)

# employees in each department.
# result = df['Department'].value_counts()
# print(result)


# new column called Bonus (10% of salary).
# df['Bonus'] = df['Salary'] * 0.10

# print(df)

# result = df[
#     (df['Experience'] > 3) &
#     (df['Salary'] > 45000)
# ]

# print(result)

# employees whose salary is above the company's average salary.
# avg = df['Salary'].mean()
# result = df[df['Salary'] > avg]
# print(result)

# the total salary paid by each department.
# result = df.groupby('Department')['Salary'].sum()
# print(result)

# average salary department-wise.

result = df.groupby('Department')['Salary'].mean()
print(result)