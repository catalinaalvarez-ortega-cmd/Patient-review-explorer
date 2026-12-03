from pathlib import Path
from ucimlrepo import fetch_ucirepo

# Download the Druglib.com dataset
dataset = fetch_ucirepo(id=461)

# Retrieve the complete dataset
df = dataset.data.original

# Create the data directory
Path("data").mkdir(exist_ok=True)

# save the dataset 
df.to_csv("data/drug_reviews.csv", index=False)

# display 5 first rows
print(f"the dataset contains {df.shape[0]} rows and {df.shape[1]} columns" )

# display
print(df.head())

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Display dataset information
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())