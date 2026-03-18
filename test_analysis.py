# Import libraries
import numpy as np
import pandas as pd


names = np.array(['Aman', 'Riya', 'Rahul', 'Sneha', 'Karan'])

marks = np.array([
    [85, 90, 88],
    [70, 65, 72],
    [95, 92, 96],
    [60, 75, 70],
    [80, 85, 78]
])


df = pd.DataFrame(marks, columns=['Math', 'Science', 'English'])
df['Name'] = names


df = df[['Name', 'Math', 'Science', 'English']]

print("Original Data:\n", df)


df['Total'] = df[['Math', 'Science', 'English']].sum(axis=1)
df['Average'] = df['Total'] / 3

print("\nWith Total & Average:\n", df)


top_student = df.loc[df['Total'].idxmax()]
print("\nTop Student:\n", top_student)


high_avg = df[df['Average'] > 75]
print("\nStudents with Average > 75:\n", high_avg)


sorted_df = df.sort_values(by='Average', ascending=False)
print("\nSorted by Average:\n", sorted_df)


def assign_grade(avg):
    if avg >= 85:
        return 'A'
    elif avg >= 70:
        return 'B'
    else:
        return 'C'

df['Grade'] = df['Average'].apply(assign_grade)

print("\nFinal Data with Grades:\n", df)