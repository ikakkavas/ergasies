Airbnb Data Pipeline – Cleaning Rules
Dataset Overview
Dataset: Airbnb Athens Listings
Original records: 15,134
Original columns: 19


Data Cleaning Rules
Duplicate listings: Checked listing IDs. No duplicates were found.
Empty columns: Removed neighbourhood_group because all 15,134 values were missing.
Missing prices: Preserved missing values (920 records). These listings are excluded from price-based calculations.
Minimum nights: Replaced 5 missing values with the median of valid values.
Review dates: Preserved missing last_review values.
Reviews per month: Preserved missing values because listings may have no reviews.
License: Preserved 511 missing values.
Text standardization: Removed unnecessary whitespace and standardized room type formatting.
Data types: Converted last_review to a date format.
Price outliers: Used the Interquartile Range (IQR) method to flag unusually high prices. Outliers were retained rather than deleted.
Coordinates: Checked latitude and longitude ranges. No invalid coordinates were found.



Final Results
Cleaned records: 15,134
Final columns: 19
Duplicate IDs: 0
Missing minimum nights: 0
Missing prices: 920
Flagged price outliers: 1,058



Conclusion
The cleaned dataset was successfully loaded into PostgreSQL and organized into fact and dimension tables for analytical queries.
