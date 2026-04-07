import pandas as pd

df = pd.read_csv("dataset.csv")

# Remove extra spaces
df.columns = df.columns.str.strip()

print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nLabel count:")
print(df['Result'].value_counts())



# Check dataset shape
print("\nDataset shape:")
print(df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())