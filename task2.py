import pandas as pd

# Load dataset
df = pd.read_csv("global_university_rankings_large.csv")

# Print rows and columns
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])