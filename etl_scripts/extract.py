import pandas as pd
from pathlib import Path


# Define the dataset path
file_path = Path("../data/source/listings.csv")

# Read the Airbnb dataset
df = pd.read_csv(file_path)

# Display the first five rows
df.head()


# Display dataset dimensions
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# Display column names and data types
df.info()


df.isnull().sum()

print("Duplicate IDs:", df["id"].duplicated().sum())


print("Zero prices:", (df["price"] == 0).sum())

print("Negative prices:", (df["price"] < 0).sum())

print("Missing prices:", df["price"].isnull().sum())


print("Minimum nights below 1:",
      (df["minimum_nights"] < 1).sum())

print("Missing minimum nights:",
      df["minimum_nights"].isnull().sum())


df["room_type"].value_counts()

print("Invalid latitude:",
      ((df["latitude"] < -90) |
       (df["latitude"] > 90)).sum())

print("Invalid longitude:",
      ((df["longitude"] < -180) |
       (df["longitude"] > 180)).sum())

df["price"].describe()