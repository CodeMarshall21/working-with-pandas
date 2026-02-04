# Data Cleaning
# Data cleaning means fixing bad data in your data set.

# Bad data could be:

# Empty cells
# Data in wrong format
# Wrong data
# Duplicates

import pandas as pd

df = pd.read_csv('data.csv')

new_df = df.dropna() # Note: By default, the dropna() method returns a new DataFrame, and will not change the original.

#If you want to change the original DataFrame, use the inplace = True argument:

#df.dropna(inplace = True)

# The fillna() method allows us to replace empty cells with a value:

# df.fillna({"Calories": 999}, inplace = True)

mean_val = df["Calories"].mean()

df.fillna({"Calories": mean_val}, inplace = True)

print(df)

# print(new_df)