import numpy as np
import pandas as pd

array_marks=np.random.randint(40, 101, size=(10, 3))
print(array_marks)

# List of student names
students = [f"Student{i}" for i in range(1, 11)]
print(students)

# Create DataFrame
df = pd.DataFrame(array_marks, columns=["Math", "Science", "English"])
df["Student"] = students

# Reorder columns to put "Student" first
df = df[["Student", "Math", "Science", "English"]]
print(df)

avg_marks=df[['Math','Science','English']].mean()
print(avg_marks)

df['total_marks']=df[['Math','Science','English']].sum(axis=1)
top_student = df.loc[df['total_marks'].idxmax()]
print(top_student)

import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
plt.bar(df['Student'], df['total_marks'], color="skyblue")
plt.title("Total Marks per Student")
plt.xlabel("Student")
plt.ylabel("Total Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()