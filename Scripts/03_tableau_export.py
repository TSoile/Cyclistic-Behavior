# ======================================
# 03_tableau_export.py
# Tableau Data Export
# Google Data Analytics Capstone
# Cyclistic Bike-Share Cyclistic Behavior
# ======================================

import pandas as pd

# ======================================
# LOAD CLEAN DATASET
# ======================================

path = r"C:\Users\user\Desktop\Cyclistic Behavior\Output\cyclistic_cleaned_final.csv"

df = pd.read_csv(
    path,
    parse_dates=["started_at", "ended_at"]
)

# ======================================
# OUTPUT FOLDER
# ======================================
output_folder = r"C:\Users\user\Desktop\Cyclistic Behavior\Output"

print("=" * 50)
print("EXPORTING TABLEAU FILES")
print("=" * 50)

# ======================================
# BIKE TYPE
# ======================================

bike_type = (
    df.groupby(
        ["rideable_type", "member_casual"]
    )
    .size()
    .reset_index(name="rides")
)

bike_type.to_csv(
    rf"{output_folder}\tableau_bike_type.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig"
)

# ======================================
# RIDES BY WEEKDAY
# ======================================

weekday = (
    df.groupby(
        ["day_of_week", "member_casual"]
    )
    .size()
    .reset_index(name="rides")
)

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday["day_of_week"] = pd.Categorical(
    weekday["day_of_week"],
    categories=weekday_order,
    ordered=True
)

weekday = weekday.sort_values("day_of_week")

weekday.to_csv(
    rf"{output_folder}\tableau_weekday_rides.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig"
)

# ======================================
# RIDES BY MONTH
# ======================================

month = (
    df.groupby(
        ["month", "member_casual"]
    )
    .size()
    .reset_index(name="rides")
)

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

month["month"] = pd.Categorical(
    month["month"],
    categories=month_order,
    ordered=True
)

month = month.sort_values("month")

month.to_csv(
    rf"{output_folder}\tableau_month_rides.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig"
)

# ======================================
# RIDES BY HOUR
# ======================================

hour = (
    df.groupby(
        ["hour", "member_casual"]
    )
    .size()
    .reset_index(name="rides")
)

hour = hour.sort_values("hour")

hour.to_csv(
    rf"{output_folder}\tableau_hour_rides.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig"
)

# ======================================
# AVERAGE RIDE LENGTH BY WEEKDAY
# ======================================

avg_weekday = (
    df.groupby(
        ["day_of_week", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
    .reset_index(name="avg_ride_length")
)

avg_weekday["day_of_week"] = pd.Categorical(
    avg_weekday["day_of_week"],
    categories=weekday_order,
    ordered=True
)

avg_weekday = avg_weekday.sort_values("day_of_week")

avg_weekday.to_csv(
    rf"{output_folder}\tableau_weekday_avg_length.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig"
)

# ======================================
# AVERAGE RIDE LENGTH BY MONTH
# ======================================

avg_month = (
    df.groupby(
        ["month", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
    .reset_index(name="avg_ride_length")
)

avg_month["month"] = pd.Categorical(
    avg_month["month"],
    categories=month_order,
    ordered=True
)

avg_month = avg_month.sort_values("month")

avg_month.to_csv(
    rf"{output_folder}\tableau_month_avg_length.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig"
)

# ======================================
# AVERAGE RIDE LENGTH BY HOUR
# ======================================

avg_hour = (
    df.groupby(
        ["hour", "member_casual"]
    )["ride_length"]
    .mean()
    .round(2)
    .reset_index(name="avg_ride_length")
)

avg_hour = avg_hour.sort_values("hour")

avg_hour.to_csv(
    rf"{output_folder}\tableau_hour_avg_length.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig"
)

print("\n" + "=" * 50)
print("TABLEAU EXPORT COMPLETED SUCCESSFULLY")
print("=" * 50)