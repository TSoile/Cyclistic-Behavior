"""
Cyclistic Bike-Share Analysis
Step 2: Explore differences between annual members and casual riders.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "Output"
INPUT_FILE = OUTPUT_DIR / "cyclistic_cleaned_final.csv"
EDA_DIR = OUTPUT_DIR / "EDA"

WEEKDAY_ORDER = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]
MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def save_table(table: pd.DataFrame, filename: str) -> None:
    table.to_csv(EDA_DIR / filename, index=False)


def main() -> None:
    if not INPUT_FILE.exists():
        raise SystemExit(
            "Cleaned dataset not found. Run Scripts/01_data_cleaning.py first."
        )

    df = pd.read_csv(
        INPUT_FILE,
        parse_dates=["started_at", "ended_at"],
    )
    EDA_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("CYCLISTIC CUSTOMER BEHAVIOR - EXPLORATORY DATA ANALYSIS")
    print("=" * 60)
    print(f"Trips included in analysis: {len(df):,}")
    print(
        "Date range: "
        f"{df['started_at'].min()} to {df['started_at'].max()}"
    )

    # 1. Trips and share by customer type.
    customer_summary = (
        df.groupby("member_casual")
        .agg(
            total_rides=("ride_id", "count"),
            average_ride_minutes=("ride_length", "mean"),
            median_ride_minutes=("ride_length", "median"),
        )
        .reset_index()
    )
    customer_summary["ride_share_pct"] = (
        customer_summary["total_rides"]
        / customer_summary["total_rides"].sum()
        * 100
    ).round(2)
    customer_summary[
        ["average_ride_minutes", "median_ride_minutes"]
    ] = customer_summary[
        ["average_ride_minutes", "median_ride_minutes"]
    ].round(2)
    customer_summary = customer_summary.sort_values(
        "total_rides", ascending=False
    )
    save_table(customer_summary, "customer_type_summary.csv")

    print("\nTrips and ride duration by customer type:")
    print(customer_summary.to_string(index=False))

    # 2. Bike type usage by customer type.
    bike_type = (
        df.groupby(["rideable_type", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    save_table(bike_type, "bike_type_by_customer.csv")

    # 3. Trip counts by weekday, month, and hour.
    weekday_rides = (
        df.groupby(["day_of_week", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    weekday_rides["day_of_week"] = pd.Categorical(
        weekday_rides["day_of_week"],
        categories=WEEKDAY_ORDER,
        ordered=True,
    )
    weekday_rides = weekday_rides.sort_values(
        ["day_of_week", "member_casual"]
    )
    save_table(weekday_rides, "rides_by_weekday.csv")

    month_rides = (
        df.groupby(["month", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    month_rides["month"] = pd.Categorical(
        month_rides["month"],
        categories=MONTH_ORDER,
        ordered=True,
    )
    month_rides = month_rides.sort_values(
        ["month", "member_casual"]
    )
    save_table(month_rides, "rides_by_month.csv")

    hour_rides = (
        df.groupby(["hour", "member_casual"])
        .size()
        .reset_index(name="rides")
        .sort_values(["hour", "member_casual"])
    )
    save_table(hour_rides, "rides_by_hour.csv")

    # 4. Average trip duration across weekday, month, and hour.
    weekday_duration = (
        df.groupby(["day_of_week", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="average_ride_minutes")
    )
    weekday_duration["day_of_week"] = pd.Categorical(
        weekday_duration["day_of_week"],
        categories=WEEKDAY_ORDER,
        ordered=True,
    )
    weekday_duration = weekday_duration.sort_values(
        ["day_of_week", "member_casual"]
    )
    save_table(weekday_duration, "average_duration_by_weekday.csv")

    month_duration = (
        df.groupby(["month", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="average_ride_minutes")
    )
    month_duration["month"] = pd.Categorical(
        month_duration["month"],
        categories=MONTH_ORDER,
        ordered=True,
    )
    month_duration = month_duration.sort_values(
        ["month", "member_casual"]
    )
    save_table(month_duration, "average_duration_by_month.csv")

    hour_duration = (
        df.groupby(["hour", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="average_ride_minutes")
        .sort_values(["hour", "member_casual"])
    )
    save_table(hour_duration, "average_duration_by_hour.csv")

    print("\nEDA tables saved to:", EDA_DIR)
    print("Completed: customer type, bike type, weekday, month, and hour analysis.")


if __name__ == "__main__":
    main()
