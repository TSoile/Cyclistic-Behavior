"""
Cyclistic Bike-Share Analysis
Step 3: Export summarized CSV files for the Tableau dashboard.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "Output"
INPUT_FILE = OUTPUT_DIR / "cyclistic_cleaned_final.csv"

WEEKDAY_ORDER = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]
MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def export_table(df: pd.DataFrame, filename: str) -> None:
    df.to_csv(
        OUTPUT_DIR / filename,
        index=False,
        sep=";",
        encoding="utf-8-sig",
    )
    print(f"Created: {filename}")


def main() -> None:
    if not INPUT_FILE.exists():
        raise SystemExit(
            "Cleaned dataset not found. Run Scripts/01_data_cleaning.py first."
        )

    df = pd.read_csv(INPUT_FILE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 55)
    print("EXPORTING TABLEAU DATA")
    print("=" * 55)

    # Bike type usage by customer type.
    bike_type = (
        df.groupby(["rideable_type", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    export_table(bike_type, "tableau_bike_type.csv")

    # Ride counts by weekday.
    weekday = (
        df.groupby(["day_of_week", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    weekday["day_of_week"] = pd.Categorical(
        weekday["day_of_week"],
        categories=WEEKDAY_ORDER,
        ordered=True,
    )
    weekday = weekday.sort_values(["day_of_week", "member_casual"])
    export_table(weekday, "tableau_weekday_rides.csv")

    # Ride counts by month.
    month = (
        df.groupby(["month", "member_casual"])
        .size()
        .reset_index(name="rides")
    )
    month["month"] = pd.Categorical(
        month["month"],
        categories=MONTH_ORDER,
        ordered=True,
    )
    month = month.sort_values(["month", "member_casual"])
    export_table(month, "tableau_month_rides.csv")

    # Ride counts by hour.
    hour = (
        df.groupby(["hour", "member_casual"])
        .size()
        .reset_index(name="rides")
        .sort_values(["hour", "member_casual"])
    )
    export_table(hour, "tableau_hour_rides.csv")

    # Average ride duration by weekday.
    avg_weekday = (
        df.groupby(["day_of_week", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="avg_ride_length")
    )
    avg_weekday["day_of_week"] = pd.Categorical(
        avg_weekday["day_of_week"],
        categories=WEEKDAY_ORDER,
        ordered=True,
    )
    avg_weekday = avg_weekday.sort_values(
        ["day_of_week", "member_casual"]
    )
    export_table(avg_weekday, "tableau_weekday_avg_length.csv")

    # Average ride duration by month.
    avg_month = (
        df.groupby(["month", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="avg_ride_length")
    )
    avg_month["month"] = pd.Categorical(
        avg_month["month"],
        categories=MONTH_ORDER,
        ordered=True,
    )
    avg_month = avg_month.sort_values(["month", "member_casual"])
    export_table(avg_month, "tableau_month_avg_length.csv")

    # Average ride duration by hour.
    avg_hour = (
        df.groupby(["hour", "member_casual"])["ride_length"]
        .mean()
        .round(2)
        .reset_index(name="avg_ride_length")
        .sort_values(["hour", "member_casual"])
    )
    export_table(avg_hour, "tableau_hour_avg_length.csv")

    print("\nAll Tableau exports completed successfully.")


if __name__ == "__main__":
    main()
