import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass


file_path = Path("../data/warehouse/listings_clean.csv")

clean_df = pd.read_csv(file_path)

clean_df["last_review"] = pd.to_datetime(
    clean_df["last_review"],
    errors="coerce"
)

print("Dataset loaded:", clean_df.shape)

username = input("PostgreSQL username: ")
password = getpass("PostgreSQL password: ")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database="airbnb_db"
)

engine = create_engine(connection_url)

# Test connection
with engine.connect() as connection:
    print(connection.execute(
        text("SELECT current_database()")
    ).scalar())

print("PostgreSQL connection successful!")

with engine.begin() as connection:
    connection.execute(text("""
        TRUNCATE TABLE
            fact_listings,
            dim_hosts,
            dim_neighbourhoods,
            dim_room_types
        RESTART IDENTITY CASCADE;
    """))

print("Project tables are ready for loading.")

hosts = clean_df[
    ["host_id", "host_profile_id", "host_name"]
].drop_duplicates(subset=["host_id"])

hosts.to_sql(
    "dim_hosts",
    engine,
    if_exists="append",
    index=False
)

print("Hosts loaded:", len(hosts))


neighbourhoods = clean_df[
    ["neighbourhood"]
].drop_duplicates()

neighbourhoods.to_sql(
    "dim_neighbourhoods",
    engine,
    if_exists="append",
    index=False
)

print("Neighbourhoods loaded:", len(neighbourhoods))


room_types = clean_df[
    ["room_type"]
].drop_duplicates()

room_types.to_sql(
    "dim_room_types",
    engine,
    if_exists="append",
    index=False
)

print("Room types loaded:", len(room_types))


neighbourhood_map = pd.read_sql(
    "SELECT neighbourhood_id, neighbourhood FROM dim_neighbourhoods",
    engine
)

room_type_map = pd.read_sql(
    "SELECT room_type_id, room_type FROM dim_room_types",
    engine
)


fact_df = clean_df.copy()

# Connect neighbourhood IDs
fact_df = fact_df.merge(
    neighbourhood_map,
    on="neighbourhood",
    how="left",
    validate="many_to_one"
)

# Connect room type IDs
fact_df = fact_df.merge(
    room_type_map,
    on="room_type",
    how="left",
    validate="many_to_one"
)

# Rename listing ID
fact_df = fact_df.rename(columns={"id": "listing_id"})

# Select the final fact table columns
fact_df = fact_df[[
    "listing_id",
    "host_id",
    "neighbourhood_id",
    "room_type_id",
    "name",
    "latitude",
    "longitude",
    "price",
    "minimum_nights",
    "number_of_reviews",
    "last_review",
    "reviews_per_month",
    "calculated_host_listings_count",
    "availability_365",
    "number_of_reviews_ltm",
    "license",
    "price_outlier"
]]

print("Fact table prepared:", fact_df.shape)
print("Missing dimension IDs:",
      fact_df[["neighbourhood_id", "room_type_id"]].isnull().sum())


fact_df.to_sql(
    "fact_listings",
    engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

print("Airbnb listings loaded successfully!")
