import pandas as pd

# Load dataset
df = pd.read_csv("global_university_rankings_large.csv")

# Identify categorical columns
categorical_cols = df.select_dtypes(include=['object']).columns

# Identify numerical columns
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns

# Print results
print("Categorical Columns:")
print(list(categorical_cols))

print("\nNumerical Columns:")
print(list(numerical_cols))