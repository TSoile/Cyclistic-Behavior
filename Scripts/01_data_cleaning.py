# ======================================
# 01_data_cleaning.py
# Google Data Analytics Capstone
# Cyclistic Bike-Share Cyclistic Behavior
# ======================================

import pandas as pd
import glob
import os

# ======================================
# STEP 1 - LOAD ALL CSV FILES
# ======================================
print(">>> RUNNING 01_data_cleaning.py <<<")

path = r"C:\Users\user\Desktop\Cyclistic Behavior\Data\*.csv"

files = glob.glob(path)

print("=" * 50)
print(f"CSV Files Found: {len(files)}")
print("=" * 50)

df = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

print("Files loaded successfully.")
print(f"Dataset Shape: {df.shape}")

# ======================================
# STEP 2 - DATASET INFORMATION
# ======================================

print("\n" + "=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

df.info()

# ======================================
# STEP 3 - CHECK MISSING VALUES
# ======================================

print("\n" + "=" * 50)
print("MISSING VALUES")
print("=" * 50)

print(df.isnull().sum())

# ======================================
# STEP 4 - CHECK DUPLICATE ROWS
# ======================================

print("\n" + "=" * 50)
print("DUPLICATE ROWS")
print("=" * 50)

duplicate_rows = df.duplicated().sum()

print(f"Duplicate Rows: {duplicate_rows}")

# Remove duplicate rows (if any)
df.drop_duplicates(inplace=True)

# ======================================
# STEP 5 - CHECK DUPLICATE RIDE IDs
# ======================================

print("\n" + "=" * 50)
print("DUPLICATE RIDE IDs")
print("=" * 50)

duplicate_ids = df["ride_id"].duplicated().sum()

print(f"Duplicate Ride IDs: {duplicate_ids}")

# ======================================
# STEP 6 - CONVERT DATETIME COLUMNS
# ======================================

print("\nConverting datetime columns...")

df["started_at"] = pd.to_datetime(df["started_at"])
df["ended_at"] = pd.to_datetime(df["ended_at"])

print("Datetime conversion completed.")

# ======================================
# STEP 7 - CREATE RIDE LENGTH
# ======================================

df["ride_length"] = (
    df["ended_at"] - df["started_at"]
).dt.total_seconds() / 60

print("Ride length column created.")

# ======================================
# STEP 8 - REMOVE INVALID RIDES
# ======================================

print("\nRemoving invalid rides...")

before = len(df)

# Remove rides shorter than 1 minute
df = df[df["ride_length"] >= 1]

# Remove rides longer than 24 hours
df = df[df["ride_length"] <= 1440]

after = len(df)

print(f"Rows Before : {before}")
print(f"Rows After  : {after}")
print(f"Rows Removed: {before-after}")

# ======================================
# STEP 9 - REMOVE MISSING COORDINATES
# ======================================

print("\nRemoving rows with missing end coordinates...")

before = len(df)

df = df.dropna(subset=["end_lat", "end_lng"])

after = len(df)

print(f"Rows Removed: {before-after}")

# ======================================
# STEP 10 - FEATURE ENGINEERING
# ======================================

print("\nCreating new columns...")

df["day_of_week"] = df["started_at"].dt.day_name()
df["month"] = df["started_at"].dt.month_name()
df["hour"] = df["started_at"].dt.hour

print("Feature engineering completed.")

# ======================================
# STEP 11 - RESET INDEX
# ======================================

df.reset_index(drop=True, inplace=True)

# ======================================
# STEP 12 - FINAL DATASET CHECK
# ======================================

print("\n" + "=" * 50)
print("FINAL DATASET")
print("=" * 50)



print("\nDataset Shape:")
print(df.shape)

print("\nRide Length Summary:")
print(df["ride_length"].describe())

# ======================================
# STEP 13 - SAVE CLEAN DATASET
# ======================================

output_folder = r"C:\Users\user\Desktop\Cyclistic Behavior\Output"

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder,
    "cyclistic_cleaned_final.csv"
)

df.to_csv(output_file, index=False)

print("\n" + "=" * 50)
print("DATASET SAVED SUCCESSFULLY")
print("=" * 50)
print(output_file)


print(">>> END OF SCRIPT <<<")