# Cyclistic Customer Behavior Analysis

## Project Overview

This project is based on the Cyclistic Bike-Share Case Study from the Google Data Analytics Professional Certificate.

The objective of the analysis is to identify behavioral differences between annual members and casual riders and provide data-driven business recommendations to help Cyclistic convert more casual riders into annual members.

---

## Business Task

Analyze historical bike-share trip data to answer the following question:

**How do annual members and casual riders use Cyclistic bikes differently?**

---

## Dataset

- Source: Divvy Trip Data
- Time Period: 12 months
- Size: Approximately 5.4 million bike trips
- Data was cleaned and processed using Python.

---

## Tools Used

- Python
- Pandas
- NumPy
- Tableau
- Git & GitHub

---

## Note

The cleaned dataset (`cyclistic_cleaned_final.csv`) is not included in this repository because it exceeds GitHub's file size limit. It can be recreated by running `01_data_cleaning.py` using the original Divvy trip datasets.

## Running the Project

1. Download the original Divvy trip datasets.
2. Place the CSV files inside the `Data` folder.
3. Run `01_data_cleaning.py`.
4. Run `02_eda.py`.
5. Run `03_tableau_export.py`.
6. Open the Tableau workbook to explore the dashboard.

## Project Workflow

### 1. Data Cleaning

- Combined 12 monthly datasets
- Removed duplicate records
- Removed missing values
- Removed invalid ride durations
- Standardized data types
- Created additional analytical columns:
  - Ride Length
  - Month
  - Day of Week
  - Hour

---

### 2. Exploratory Data Analysis (EDA)

Performed analysis on:

- Customer Type
- Bike Type Usage
- Ride Trends by:
  - Day of Week
  - Month
  - Hour
- Average Ride Duration by:
  - Day of Week
  - Month
  - Hour

---

### 3. Data Visualization

Created an interactive Tableau dashboard including:

- Bike Type Usage by Customer Type
- Ride Trends by Day of Week
- Ride Trends by Month
- Ride Trends by Hour
- Average Ride Duration by Day of Week
- Average Ride Duration by Month
- Average Ride Duration by Hour

---

## Key Insights

- Annual members generate significantly more rides than casual riders.
- Casual riders take considerably longer rides on average.
- Member usage follows weekday commuting patterns with clear morning and evening peaks.
- Casual riders are most active during weekends and throughout the summer months.
- Electric bikes are the most frequently used bike type for both customer groups.

---

## Business Recommendations

1. Launch weekend membership promotions targeting casual riders.

2. Offer seasonal membership discounts during peak summer months.

3. Create marketing campaigns highlighting the cost savings of annual memberships for frequent recreational riders.

---

## Repository Structure

```
Cyclistic-Behavior/
│
├── Data/
│
├── Output/
│   ├── cyclistic_cleaned_final.csv
│   ├── tableau_bike_type.csv
│   ├── tableau_weekday_rides.csv
│   ├── tableau_month_rides.csv
│   ├── tableau_hour_rides.csv
│   ├── tableau_weekday_avg_length.csv
│   ├── tableau_month_avg_length.csv
│   └── tableau_hour_avg_length.csv
│
├── Scripts/
│   ├── 01_data_cleaning.py
│   ├── 02_eda.py
│   └── 03_tableau_export.py
│
└── README.md
```

---

## Dashboard Preview



![Cyclistic Customer Behavior Analysis Dashboard](Tableau/Dashboard.png)


---

## Author

**Theofylaktos Soilemetzidis**

Computer Science Graduate

Google Data Analytics Professional Certificate

- GitHub: (https://github.com/TSoile)
- LinkedIn: (https://www.linkedin.com/in/theofylaktos-soilemetzidis-1122582b3/)