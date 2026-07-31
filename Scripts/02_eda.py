# ======================================
# 02_eda.py
# Exploratory Data Analysis (EDA)
# Google Data Analytics Capstone
# Cyclistic Bike-Share Cyclistic Behavior
# ======================================

import pandas as pd

# ======================================
# STEP 1 - LOAD CLEAN DATASET
# ======================================

path = r"C:\Users\user\Desktop\Cyclistic Behavior\Output\cyclistic_cleaned_final.csv"

df = pd.read_csv(
    path,
    parse_dates=["started_at", "ended_at"]
)

print("=" * 50)
print("CLEAN DATASET LOADED")
print("=" * 50)

print(f"Dataset Shape: {df.shape}")

# ======================================
# STEP 2 - DATASET INFORMATION
# ======================================

print("\n" + "=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

df.info()

# ======================================
# STEP 3 - TOTAL RIDES
# ======================================

print("\n" + "=" * 50)
print("TOTAL RIDES")
print("=" * 50)

total_rides = len(df)

print(f"Total Rides: {total_rides:,}")

# ======================================
# STEP 4 - RIDES BY CUSTOMER TYPE
# ======================================

print("\n" + "=" * 50)
print("RIDES BY CUSTOMER TYPE")
print("=" * 50)

customer_type = df["member_casual"].value_counts()

print(customer_type)

# ======================================
# STEP 5 - PERCENTAGE OF RIDES
# ======================================

print("\n" + "=" * 50)
print("PERCENTAGE OF RIDES")
print("=" * 50)

customer_percentage = (
    df["member_casual"]
    .value_counts(normalize=True)
    * 100
).round(2)

print(customer_percentage)

# ======================================
# STEP 6 - AVERAGE RIDE LENGTH
# ======================================

print("\n" + "=" * 50)
print("AVERAGE RIDE LENGTH")
print("=" * 50)

average_ride = (
    df.groupby("member_casual")["ride_length"]
    .mean()
    .round(2)
)

print(average_ride)

# ======================================
# STEP 7 - MEDIAN RIDE LENGTH
# ======================================

print("\n" + "=" * 50)
print("MEDIAN RIDE LENGTH")
print("=" * 50)

median_ride = (
    df.groupby("member_casual")["ride_length"]
    .median()
    .round(2)
)

print(median_ride)

# ======================================
# STEP 8 - RIDE LENGTH STATISTICS
# ======================================

print("\n" + "=" * 50)
print("RIDE LENGTH STATISTICS")
print("=" * 50)

ride_stats = (
    df.groupby("member_casual")["ride_length"]
    .agg([
        "count",
        "mean",
        "median",
        "min",
        "max",
        "std"
    ])
    .round(2)
)

print(ride_stats)

# ======================================
# STEP 9 - BIKE TYPE ANALYSIS
# ======================================

print("\n" + "=" * 50)
print("BIKE TYPE ANALYSIS")
print("=" * 50)

bike_type = pd.crosstab(
    df["rideable_type"],
    df["member_casual"]
)

print(bike_type)

# ======================================
# STEP 10 - RIDES BY WEEKDAY
# ======================================

print("\n" + "=" * 50)
print("RIDES BY WEEKDAY")
print("=" * 50)

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

rides_by_weekday = pd.crosstab(
    df["day_of_week"],
    df["member_casual"]
)

rides_by_weekday = rides_by_weekday.reindex(weekday_order)

print(rides_by_weekday)

# ======================================
# STEP 11 - AVERAGE RIDE LENGTH BY WEEKDAY
# ======================================

print("\n" + "=" * 50)
print("AVERAGE RIDE LENGTH BY WEEKDAY")
print("=" * 50)

avg_weekday = (
    df.groupby(
        ["day_of_week", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
)

avg_weekday = avg_weekday.reindex(
    weekday_order,
    level=0
)

print(avg_weekday)

# ======================================
# STEP 12 - RIDES BY MONTH
# ======================================

print("\n" + "=" * 50)
print("RIDES BY MONTH")
print("=" * 50)

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

rides_by_month = pd.crosstab(
    df["month"],
    df["member_casual"]
)

rides_by_month = rides_by_month.reindex(month_order)

print(rides_by_month)

# ======================================
# STEP 13 - AVERAGE RIDE LENGTH BY MONTH
# ======================================

print("\n" + "=" * 50)
print("AVERAGE RIDE LENGTH BY MONTH")
print("=" * 50)

avg_month = (
    df.groupby(
        ["month", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
)

avg_month = avg_month.reindex(
    month_order,
    level=0
)

print(avg_month)

# ======================================
# STEP 14 - RIDES BY HOUR
# ======================================

print("\n" + "=" * 50)
print("RIDES BY HOUR")
print("=" * 50)

rides_by_hour = pd.crosstab(
    df["hour"],
    df["member_casual"]
)

print(rides_by_hour)

# ======================================
# STEP 15 - AVERAGE RIDE LENGTH BY HOUR
# ======================================

print("\n" + "=" * 50)
print("AVERAGE RIDE LENGTH BY HOUR")
print("=" * 50)

avg_hour = (
    df.groupby(
        ["hour", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
)

print(avg_hour)

