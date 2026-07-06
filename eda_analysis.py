import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read dataset
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset_APP.xlsx")

# First 5 rows
print(df.head())

# Dataset information
print(df.info())

# Summary statistics
print(df.describe())

# Correlation
print(df.corr(numeric_only=True))

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df["Total_Sales"], bins=10)
plt.title("Total Sales Distribution")
plt.xlabel("Total Sales")
plt.ylabel("Count")
plt.savefig("histogram.png")
plt.show()

# Bar Chart
top_products = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(8,5))
top_products.plot(kind="bar")
plt.title("Top 5 Products by Sales")
plt.ylabel("Sales")
plt.savefig("bar_chart.png")
plt.show()

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="Blues")
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.show()

print("EDA Completed Successfully!")