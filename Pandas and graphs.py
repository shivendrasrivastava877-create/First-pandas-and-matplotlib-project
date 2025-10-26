import pandas as pd
import matplotlib.pyplot as plt

# Creating a small DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Alice', None],
    'Age': [25, 30, 35, 40, None, 28, 25, 22],
    'City': ['New York', 'London', 'Paris', 'London', 'Paris', 'New York', 'New York', 'Tokyo'],
    'Score': [85, 90, 95, None, 70, 88, 85, 60]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# ----------- Existing Pandas Operations -----------

print("\n1. head():\n", df.head())
print("\n2. tail():\n", df.tail())
print("\n3. info():")
print(df.info())
print("\n4. describe():\n", df.describe())
print("\n5. shape:\n", df.shape)
print("\n6. columns:\n", df.columns)
print("\n7. dtypes:\n", df.dtypes)
print("\n8. loc[]:\n", df.loc[0:2, ['Name', 'Age']])
print("\n9. iloc[]:\n", df.iloc[0:3, 0:2])
print("\n10. query():\n", df.query("Age > 30"))
print("\n11. drop():\n", df.drop(columns='City'))
print("\n12. rename():\n", df.rename(columns={'Score': 'Marks'}))
print("\n13. sort_values():\n", df.sort_values(by='Age'))
df_fill = df.fillna({'Age': df['Age'].mean(), 'Score': df['Score'].mean()})
print("\n14. fillna():\n", df_fill)
print("\n15. dropna():\n", df.dropna())
print("\n16. replace():\n", df.replace({'City': {'London': 'LONDON CITY'}}))
print("\n17. drop_duplicates():\n", df.drop_duplicates())
print("\n18. groupby():\n", df.groupby('City')['Score'].mean())
print("\n19. aggregation:\n", df.groupby('City').agg({'Age': ['mean', 'max']}))
print("\n20. count():\n", df.count())

# ----------- Matplotlib Visualizations -----------

# Before plotting, fill missing values to avoid NaN errors
df_plot = df.fillna({'Age': df['Age'].mean(), 'Score': df['Score'].mean()})

# 1. BAR PLOT - average Score by City
city_scores = df_plot.groupby('City')['Score'].mean()
plt.figure(figsize=(6, 4))
plt.bar(city_scores.index, city_scores.values, color='skyblue')
plt.title("Average Score by City")
plt.xlabel("City")
plt.ylabel("Average Score")
plt.show()

# 2. LINE PLOT - Age vs Score
plt.figure(figsize=(6, 4))
plt.plot(df_plot['Age'], df_plot['Score'], marker='o', color='orange')
plt.title("Line Plot - Age vs Score")
plt.xlabel("Age")
plt.ylabel("Score")
plt.grid(True)
plt.show()

# 3. SCATTER PLOT - Age vs Score
plt.figure(figsize=(6, 4))
plt.scatter(df_plot['Age'], df_plot['Score'], color='green')
plt.title("Scatter Plot - Age vs Score")
plt.xlabel("Age")
plt.ylabel("Score")
plt.show()

# 4. HISTOGRAM - Distribution of Scores
plt.figure(figsize=(6, 4))
plt.hist(df_plot['Score'], bins=5, color='purple', edgecolor='black')
plt.title("Histogram - Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()
