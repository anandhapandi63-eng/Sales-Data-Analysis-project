import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Show first rows
print("Dataset Preview:")
print(df.head())

# Dataset info
print("\nRows and Columns:", df.shape)
print("\nColumns:", df.columns)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna(0)

# Create Total Sales column if needed
if "Total_Sales" not in df.columns:
    df["Total_Sales"] = df["Quantity"] * df["Price"]

# Metrics
total_sales = df["Total_Sales"].sum()
avg_sales = df["Total_Sales"].mean()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()

print("\nSALES REPORT")
print("-" * 30)
print("Total Revenue:", total_sales)
print("Average Sales:", avg_sales)
print("Best Selling Product:", best_product)