import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Questions
# 1.
df = pd.read_csv('Customers.csv')
print(df.head())

'''# 2.
print(df.isnull().sum())

# 3.
x = df.rename(columns={'Annual Income ($)':'annual_income'})
print(x.columns)

# 4.
y = df['Annual Income ($)'].mean()
print("Average of annual income : ", y)

# 5.
x_1 = df['Profession'].value_counts()
print(x_1)

# 6.
x=(np.min(df['Spending Score (1-100)']))
print("Minimum:",x)

y = (np.max(df['Spending Score (1-100)']))
print("Maximum:",y)

# 7.
x = df['Age']
plt.hist(x)
plt.show()

# 8.
x = df['Age']
y = df['Spending Score (1-100)']
plt.scatter(x,y,color = 'blue')
plt.xlabel('Age')
plt.ylabel('Spending Score (1-100)')
plt.show()

# 9.
x = df.drop_duplicates()
print(x)'''

# 10.
#x = df.rename(columns = str.lower().str.replace(' ','_'))
#print(x.columns)

x = df.columns.str.lower().str.replace(' ','_')
print(x)







