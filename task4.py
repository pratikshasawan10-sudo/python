import pandas as pd

# Load dataset
df = pd.read_csv("global_university_rankings_large.csv")

# Check current datatypes
print("Before Conversion:\n")
print(df.dtypes)

# Convert datatypes

# Convert numeric columns
df['rank'] = pd.to_numeric(df['rank'], errors='coerce')
df['score'] = pd.to_numeric(df['score'], errors='coerce')

# Convert text columns
df['university_name'] = df['university_name'].astype(str)
df['country'] = df['country'].astype('category')

# Convert date column (if present)
# df['year'] = pd.to_datetime(df['year'], errors='coerce')

# Check updated datatypes
print("\nAfter Conversion:\n")
print(df.dtypes)

# Save updated file
df.to_csv("converted_data.csv", index=False)

print("\nDatatype conversion completed!")
