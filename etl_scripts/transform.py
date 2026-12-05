import pandas as pd
import numpy as np
from pathlib import Path


# Load the original Airbnb dataset
file_path = Path("../data/source/listings.csv")

df = pd.read_csv(file_path)

print("Original dataset:", df.shape)


# Create a copy for transformation
clean_df = df.copy()

# Remove completely empty columns
clean_df = clean_df.drop(columns=["neighbourhood_group"])

print("Dataset after removing empty columns:", clean_df.shape)


# Remove duplicate listing IDs
clean_df = clean_df.drop_duplicates(subset=["id"], keep="first")

print("Duplicates remaining:", clean_df["id"].duplicated().sum())


# Fill missing minimum_nights with the median
median_nights = clean_df["minimum_nights"].median()

clean_df["minimum_nights"] = clean_df["minimum_nights"].fillna(
    median_nights
)

print("Missing minimum nights:",
      clean_df["minimum_nights"].isnull().sum())

print("Median minimum nights used:", median_nights)


# Remove unnecessary spaces from text columns
text_columns = [
    "name",
    "host_name",
    "neighbourhood",
    "room_type",
    "license"
]

for column in text_columns:
    clean_df[column] = clean_df[column].str.strip()

# Standardize room type formatting
clean_df["room_type"] = clean_df["room_type"].str.lower()

print(clean_df["room_type"].value_counts())



# Convert dates
clean_df["last_review"] = pd.to_datetime(
    clean_df["last_review"],
    errors="coerce"
)

# Ensure numeric columns have correct types
clean_df["price"] = pd.to_numeric(
    clean_df["price"],
    errors="coerce"
)

clean_df["minimum_nights"] = clean_df["minimum_nights"].astype(int)

print(clean_df.dtypes)



# Calculate the IQR
Q1 = clean_df["price"].quantile(0.25)
Q3 = clean_df["price"].quantile(0.75)

IQR = Q3 - Q1

upper_limit = Q3 + (1.5 * IQR)

# Flag unusually expensive listings
clean_df["price_outlier"] = (
    clean_df["price"] > upper_limit
)

print("Upper price threshold:", upper_limit)

print("Price outliers:",
      clean_df["price_outlier"].sum())


quality_report = pd.DataFrame({
    "Column": clean_df.columns,
    "Missing Values": clean_df.isnull().sum().values,
    "Data Type": clean_df.dtypes.astype(str).values
})

quality_report


# Create output folder
output_folder = Path("../data/warehouse")
output_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
clean_df.to_csv(
    output_folder / "listings_clean.csv",
    index=False
)

# Save data quality report
quality_report.to_csv(
    output_folder / "data_quality_report.csv",
    index=False
)

print("Cleaned dataset saved successfully!")
print("Final dataset shape:", clean_df.shape)




# Display final transformation summary

print("TRANSFORMATION SUMMARY")
print("----------------------")

print("Original records:", len(df))
print("Cleaned records:", len(clean_df))

print("Duplicate IDs:",
      clean_df["id"].duplicated().sum())

print("Missing prices:",
      clean_df["price"].isnull().sum())

print("Missing minimum nights:",
      clean_df["minimum_nights"].isnull().sum())

print("Price outliers:",
      clean_df["price_outlier"].sum())

print("Final columns:", len(clean_df.columns))