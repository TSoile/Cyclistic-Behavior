"""
Cyclistic Bike-Share Analysis
Step 1: Load, clean, and prepare the trip data.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "Data"
OUTPUT_DIR = PROJECT_ROOT / "Output"
OUTPUT_FILE = OUTPUT_DIR / "cyclistic_cleaned_final.csv"

REQUIRED_COLUMNS = {
    "ride_id",
    "rideable_type",
    "started_at",
    "ended_at",
    "member_casual",
}


def main() -> None:
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise SystemExit(
            "No CSV files found in the Data folder. "
            "Download the Divvy trip data and place the monthly CSV files in Data/."
        )

    print(f"Found {len(csv_files)} CSV file(s).")
    frames = [pd.read_csv(file, usecols=sorted(REQUIRED_COLUMNS)) for file in csv_files]
    df = pd.concat(frames, ignore_index=True)

    missing_columns = REQUIRED_COLUMNS.difference(df.columns)
    if missing_columns:
        raise ValueError(
            "The input data is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    print(f"Rows loaded: {len(df):,}")
    print(f"Columns loaded: {len(df.columns):,}")

    # Remove exact duplicate records first.
    exact_duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    # A ride_id should identify one trip. Keep the first record if an ID repeats.
    duplicate_ride_ids = int(df["ride_id"].duplicated().sum())
    df = df.drop_duplicates(subset="ride_id", keep="first").copy()

    print(f"Exact duplicate rows removed: {exact_duplicates:,}")
    print(f"Duplicate ride IDs removed: {duplicate_ride_ids:,}")

    # Parse timestamps; invalid or missing timestamps become NaT.
    df["started_at"] = pd.to_datetime(df["started_at"], errors="coerce")
    df["ended_at"] = pd.to_datetime(df["ended_at"], errors="coerce")

    rows_before_date_filter = len(df)
    df = df.dropna(subset=["started_at", "ended_at"]).copy()
    print(
        "Rows removed because of missing/invalid timestamps: "
        f"{rows_before_date_filter - len(df):,}"
    )

    # Calculate trip duration in minutes.
    df["ride_length"] = (
        df["ended_at"] - df["started_at"]
    ).dt.total_seconds() / 60

    # Exclude non-positive trips and trips longer than 24 hours.
    rows_before_duration_filter = len(df)
    valid_duration = df["ride_length"].between(1, 1440, inclusive="both")
    df = df.loc[valid_duration].copy()

    print(
        "Rows removed by duration rules (<1 minute or >24 hours): "
        f"{rows_before_duration_filter - len(df):,}"
    )

    # Keep only records with the two categories required for this analysis.
    rows_before_category_filter = len(df)
    df = df.dropna(subset=["member_casual", "rideable_type"]).copy()
    df = df[
        df["member_casual"].isin(["member", "casual"])
    ].copy()

    print(
        "Rows removed because of missing/invalid customer or bike type: "
        f"{rows_before_category_filter - len(df):,}"
    )

    # Feature engineering for time-based analysis.
    df["day_of_week_num"] = df["started_at"].dt.dayofweek
    df["day_of_week"] = df["started_at"].dt.day_name()
    df["month_num"] = df["started_at"].dt.month
    df["month"] = df["started_at"].dt.month_name()
    df["hour"] = df["started_at"].dt.hour

    df = df.sort_values("started_at").reset_index(drop=True)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaning completed.")
    print(f"Final dataset shape: {df.shape[0]:,} rows × {df.shape[1]:,} columns")
    print(f"Date range: {df['started_at'].min()} to {df['started_at'].max()}")
    print(f"Cleaned dataset saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
