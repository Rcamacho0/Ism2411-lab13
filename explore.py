#1. A boolean selects rows from a dataframed from wether they are true or false
#2 One bracket returns a series while. two brackets returns a dataframe
#3 I would choose pandas over excel because it is faster and more efficient for large datasets. 
print("---Exercise 1---") #pandas means panel data

import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("---Exercise 2---")
south = df[df['region'] == 'South'] # does south equal the region


print(len(south)) # 1000
print(south.head()) 

print("---Exercise 3---")
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

print("---Exercise 4---")
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head()) # strict parentheses are required around each independant condition

 # 500

print("---Exercise 5---")

df['per_unit'] = df['revenue'] / df['quantity'] # create a new column called per_unit that is revenue divided by quantity

print(df.head())
print(df['per_unit'].mean())

print("---Exercise 6---")
print(df['region'].unique())
print(df['region'].value_counts()) # count the number of occurrences of each region

print("---Exercise 7---")
df_subset = df[['region', 'product', 'revenue']] # create a new dataframe with only the region, revenue, and quantity columns
print(df_subset.shape)

print("---Exercise 8---")
df.to_csv('data/explored.csv', index=False) # save the dataframe to a new csv file called explored.csv