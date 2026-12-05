Airbnb Rental Property Analysis – Athens, Greece

Project Overview

This project develops an ETL (Extract, Transform, Load) data pipeline to process Airbnb rental property listings in Athens, Greece.

The objective is to extract Airbnb listing data, clean and transform it using Python, store it in a PostgreSQL database, and perform SQL analysis to identify rental market trends.

Project Difficulty

Beginner–Intermediate

Technologies Used
Python
Pandas
NumPy
Jupyter Notebook
PostgreSQL
DBeaver
SQLAlchemy
Git and GitHub
Dataset

Source: Inside Airbnb

Dataset: Athens Detailed Listings

Original dataset:

15,134 records
19 columns


Project Structure
text
project-1/
│
├── data/
│   ├── source/
│   └── warehouse/
│
├── etl_scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load_to_postgres.py
│
├── sql_scripts/
│   ├── create_tables.sql
│   └── validation_queries.sql
│
├── documentation/
│   ├── cleaning_rules.md
│   └── etl_flow.png
│
├── tests/
├── README.md
├── requirements.txt
└── .gitignore

ETL Pipeline
1. Extraction

The extraction stage reads the original Airbnb CSV dataset using Pandas.

2. Transformation

The transformation stage:

Checks duplicate listing IDs.
Removes completely empty columns.
Handles missing minimum-night values.
Standardizes text columns.
Converts review dates.
Identifies unusually high prices using the IQR method.
Generates a data quality report.


3. Loading

The loading stage uses Python, SQLAlchemy and psycopg2 to load the cleaned data into PostgreSQL.

Database name: airbnb_db

Tables:

fact_listings
dim_hosts
dim_neighbourhoods
dim_room_types


4. SQL Analysis

Three analytical queries investigate:

Average rental prices by neighbourhood.
Price and review comparisons by room type.
Host performance and listing activity.
Data Quality Results
Metric	Result
Original records	15,134
Cleaned records	15,134
Duplicate IDs	0
Missing prices	920
Missing minimum nights after cleaning	0
Flagged price outliers	1,058

Missing prices and other legitimate unknown values are documented and preserved.

Pipeline Success Criteria
Successfully extract all 15,134 source records.
Complete all transformations without errors.
Ensure no duplicate listing IDs remain.
Ensure no missing minimum-night values remain.
Successfully load all 15,134 listings into PostgreSQL.
Ensure all listing foreign keys reference valid dimension records.
Successfully execute three analytical SQL queries.
Documentation

Additional documentation:

documentation/cleaning_rules.md: Data cleaning decisions.
documentation/etl_flow.png: ETL pipeline diagram.

Author

Giannis Kakkavas

Conclusion

The project demonstrates a complete beginner–intermediate ETL workflow using Python and PostgreSQL. The resulting database provides a structured foundation for Airbnb rental property analysis.
