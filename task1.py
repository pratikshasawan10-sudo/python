import pandas as pd

file_name = input("global_university_rankings_large.csv ")

df = pd.read_csv(file_name)
print("\nDataset Loaded Successfully!\n")
print(df.head())