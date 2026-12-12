
import pandas as pd
import os
print(os.getcwd())
print(os.path.exists("cafe_info.csv"))

# 1. Load the CSV and display the first five rows

data = pd.read_csv("cafe_info.csv") #Load the csv


display(data.head())

# 2. Count exact duplicates before removing them
print("Duplicate rows:", data.duplicated().sum())

# 3. Remove exact duplicate rows
data = data.drop_duplicates()

# 4. Strip extra spaces and convert express values to lowercase
data["express"] = data["express"].str.strip().str.lower()

# 5. Convert distance_km to numeric values
data["distance_km"] = pd.to_numeric(
    data["distance_km"], errors="coerce"
)

# 6. Keep rows with valid distance and observed delivery time
data = data.dropna(subset=["distance_km", "delivery_minutes"])

# 7. Print the number of rows remaining
print("Rows remaining:", len(data))

# 8. Display the cleaned data
display(data.head())
