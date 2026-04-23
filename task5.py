import numpy as np
import pandas as pd

# Step 1: Create NumPy arrays
names = np.array(["A", "B", "C", "D"])
marks = np.array([85, 90, 78, 88])
age = np.array([20, 21, 19, 22])

# Step 2: Create Pandas DataFrame using NumPy arrays
df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Age": age
})

# Step 3: Display DataFrame
print("Data:\n", df)

# Step 4: Basic Analysis using Pandas
print("\nAverage Marks:", df["Marks"].mean())
print("Maximum Marks:", df["Marks"].max())

# Step 5: NumPy Operations on column
bonus_marks = np.array(df["Marks"]) + 5
df["Bonus Marks"] = bonus_marks

# Step 6: Filter data
top_students = df[df["Marks"] > 80]

# Step 7: Final Output
print("\nUpdated Data:\n", df)
print("\nTop Students:\n", top_students)
