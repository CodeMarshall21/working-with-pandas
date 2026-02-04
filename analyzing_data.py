import pandas as pd

# Note: if the number of rows is not specified, the head() method will return the top 5 rows.

df = pd.read_csv('students.csv')
print(df.head(3))
print (df.info()) 