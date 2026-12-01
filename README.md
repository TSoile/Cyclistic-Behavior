# Cyclistic Customer Behavior Analysis

A data analytics portfolio project exploring how Cyclistic annual members and casual riders use a bike-share service differently.

**Tools:** Python · Pandas · Tableau · Git/GitHub  
**Project type:** Google Data Analytics Professional Certificate capstone

## Business task

Cyclistic wants to understand how annual members and casual riders use its bikes differently. The goal of this analysis is to identify behavioral patterns that can inform marketing strategies aimed at converting casual riders into annual members.

The main question is:

> How do annual members and casual riders use Cyclistic bikes differently?

## Dataset

- **Source:** [Divvy Trip Data](https://divvy-tripdata.s3.amazonaws.com/index.html)
- **Period analyzed:** April 2020–March 2021 (12 consecutive monthly files).
- **Raw trips loaded:** 3,489,748.
- **Cleaned trips retained:** 3,426,550.
- **Input format:** Monthly CSV files.

The original trip files are not included in this repository. Download the required monthly CSV files and place them in the `Data/` folder. See [Data/README.md](Data/README.md).

## Repository structure

```text
Cyclistic-Behavior/
├── Data/
│   └── README.md
├── Output/
│   ├── EDA/                         # Summary tables created by the EDA script
│   └── tableau_*.csv                # Aggregated data for Tableau
├── Scripts/
│   ├── 01_data_cleaning.py
│   ├── 02_eda.py
│   └── 03_tableau_export.py
├── Tableau/
│   ├── Cyclistic Customer Behavior Analysis.twb
│   └── Dashboard.png
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/TSoile/Cyclistic-Behavior.git
cd Cyclistic-Behavior
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Add the source data

Download the monthly Divvy trip CSV files and place them directly inside `Data/`. Keep the original CSV files unchanged.

### 5. Run the analysis pipeline

Run these commands from the repository root, in order:

```bash
python Scripts/01_data_cleaning.py
python Scripts/02_eda.py
python Scripts/03_tableau_export.py
```

The scripts use paths relative to the project, so the repository does not depend on a particular computer username or folder location.

## Analysis workflow

### 1. Data preparation

The cleaning script:

- Loads and combines the CSV files found in `Data/`.
- Checks that the required analysis columns are present.
- Removes exact duplicate rows and duplicate ride IDs.
- Parses trip start and end timestamps.
- Removes rows with invalid timestamps.
- Calculates ride duration in minutes.
- Excludes trips shorter than one minute or longer than 24 hours.
- Excludes rows with missing or unsupported customer and bike categories.
- Creates time-based features for weekday, month, and hour.
- Saves the cleaned dataset to `Output/cyclistic_cleaned_final.csv`.

These are the project's documented cleaning rules. The scripts print row counts so the impact of each step can be reviewed after execution.

### 2. Exploratory data analysis

The EDA script compares member and casual rider behavior across:

- Total trips and percentage of trips by customer type.
- Average and median ride duration.
- Bike type usage.
- Trips by weekday, month, and hour.
- Average ride duration by weekday, month, and hour.

Summary tables are saved in `Output/EDA/`.

### 3. Tableau preparation and visualization

The Tableau export script creates aggregated CSV files for:

- Bike type usage by customer type.
- Ride counts by weekday, month, and hour.
- Average ride duration by weekday, month, and hour.

The Tableau workbook and dashboard preview are available in the `Tableau/` folder.

## Results from the 12-month sample

The following figures were calculated by applying the project's documented cleaning logic to the 12 uploaded monthly files (April 2020–March 2021). They are descriptive results from this sample.

| Cleaning step | Rows |
|---|---:|
| Raw trips loaded | 3,489,748 |
| Exact duplicate rows removed | 0 |
| Duplicate ride IDs removed | 209 |
| Invalid/missing timestamps removed | 0 |
| Trips outside the 1–1,440 minute duration range removed | 62,989 |
| Final cleaned trips | 3,426,550 |

### Member vs. casual riders

| Customer type | Trips | Share of trips | Average ride duration | Median ride duration |
|---|---:|---:|---:|---:|
| Casual | 1,407,632 | 41.08% | 36.81 minutes | 21.45 minutes |
| Member | 2,018,918 | 58.92% | 15.85 minutes | 11.68 minutes |

### Initial behavioral observations

- Members account for the larger share of trips overall (58.92%).
- Casual riders take considerably longer trips on average: 36.81 minutes compared with 15.85 minutes for members.
- Member rides are much more concentrated on weekdays. Casual rides are relatively more concentrated on weekends; casual trips exceed member trips on Saturday, while Sunday counts are almost equal.
- Both customer groups have their highest trip count at 17:00.
- August 2020 has the highest monthly trip volume in the analyzed period, with 608,945 trips.
- Trip volume drops during winter and rises again in March 2021. This pattern should be interpreted cautiously because the period overlaps with the COVID-19 pandemic.

**Important context:** This is a 12-consecutive-month sample from April 2020 through March 2021, not the 2020 calendar year. The period overlaps with COVID-19 and may not represent normal bike-share demand. The observations are descriptive and do not establish why customers choose a membership type.

## Business questions to investigate

1. Do casual riders take longer trips than annual members?
2. Are annual members more active on weekdays?
3. Do casual riders show stronger weekend or seasonal usage?
4. Which bike types are most popular within each customer group?
5. At what times of day does each customer group use the service most?

## Recommendations to evaluate

Potential strategies to test, subject to further analysis, include:

- Weekend-focused membership campaigns for frequent casual riders.
- Seasonal promotions during periods of high casual-rider activity.
- Messaging that compares the value of an annual membership with repeated casual trips.

Recommendations should be supported by the actual results and, where possible, tested through measurable campaigns. The project does not assume that observed ride patterns alone prove why a customer chooses a particular membership.

## Dashboard preview

![Cyclistic Customer Behavior Analysis Dashboard](Tableau/Dashboard.png)

## Limitations and next steps

- The source trip CSVs are not stored in this repository; users must download them separately.
- The analysis describes trip behavior and does not include customer demographics, survey responses, or campaign conversion data.
- The sample overlaps with the COVID-19 pandemic, which may have affected travel patterns.
- Ride counts and average ride duration are descriptive measures; they do not establish customer motivation or causation.
- Re-run the pipeline whenever the source data changes so that the dashboard and reported findings remain consistent.

## Author

**Theofylaktos Soilemetzidis**  
BSc Computer Science · Google Data Analytics Professional Certificate

- GitHub: [TSoile](https://github.com/TSoile)
- LinkedIn: [Profile](https://www.linkedin.com/in/theofylaktos-soilemetzidis-1122582b3/)
