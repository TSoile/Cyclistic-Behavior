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
- **Current sample:** 9 monthly files covering April–December 2020 (3,114,796 raw trips). After the documented cleaning rules, 3,057,279 trips remained.
- **Input format:** Monthly CSV files.

The original trip files are not included in this repository. Download the required monthly CSV files and place them in the \`Data/\` folder. See [Data/README.md](Data/README.md).

## Repository structure

\`\`\`text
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
\`\`\`

## Getting started

### 1. Clone the repository

\`\`\`bash
git clone https://github.com/TSoile/Cyclistic-Behavior.git
cd Cyclistic-Behavior
\`\`\`

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

\`\`\`powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
\`\`\`

**macOS / Linux:**

\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

### 3. Install dependencies

\`\`\`bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
\`\`\`

### 4. Add the source data

Download the monthly Divvy trip CSV files and place them directly inside \`Data/\`. Keep the original CSV files unchanged.

### 5. Run the analysis pipeline

Run these commands from the repository root, in order:

\`\`\`bash
python Scripts/01_data_cleaning.py
python Scripts/02_eda.py
python Scripts/03_tableau_export.py
\`\`\`

The scripts use paths relative to the project, so the repository does not depend on a particular computer username or folder location.

## Analysis workflow

### 1. Data preparation

The cleaning script:

- Loads and combines the CSV files found in \`Data/\`.
- Checks that the required analysis columns are present.
- Removes exact duplicate rows and duplicate ride IDs.
- Parses trip start and end timestamps.
- Removes rows with invalid timestamps.
- Calculates ride duration in minutes.
- Excludes trips shorter than one minute or longer than 24 hours.
- Excludes rows with missing or unsupported customer and bike categories.
- Creates time-based features for weekday, month, and hour.
- Saves the cleaned dataset to \`Output/cyclistic_cleaned_final.csv\`.

These are the project's documented cleaning rules. The scripts print row counts so the impact of each step can be reviewed after execution.

### 2. Exploratory data analysis

The EDA script compares member and casual rider behavior across:

- Total trips and percentage of trips by customer type.
- Average and median ride duration.
- Bike type usage.
- Trips by weekday, month, and hour.
- Average ride duration by weekday, month, and hour.

Summary tables are saved in \`Output/EDA/\`.

### 3. Tableau preparation and visualization

The Tableau export script creates aggregated CSV files for:

- Bike type usage by customer type.
- Ride counts by weekday, month, and hour.
- Average ride duration by weekday, month, and hour.

The Tableau workbook and dashboard preview are available in the \`Tableau/\` folder.


## Results from the currently available sample

The following results were calculated from the nine uploaded monthly files (April–December 2020), after applying the cleaning rules above:

| Metric | Result |
|---|---:|
| Raw trips loaded | 3,114,796 |
| Exact duplicate rows removed | 0 |
| Duplicate ride IDs removed | 209 |
| Invalid/missing timestamps removed | 0 |
| Trips outside the 1–1,440 minute duration range removed | 57,308 |
| Final cleaned trips | 3,057,279 |

### Member vs. casual riders

| Customer type | Trips | Share of trips | Average ride duration |
|---|---:|---:|---:|
| Casual | 1,296,915 | 42.42% | 37.38 minutes |
| Member | 1,760,364 | 57.58% | 16.12 minutes |

### Initial behavioral observations

- Members account for the larger share of trips overall.
- Casual riders have a substantially longer average ride duration.
- Casual ride counts exceed member ride counts on Saturdays and Sundays in this sample; member ride counts are higher on each weekday.
- Both customer groups have their highest trip count at 17:00.
- August has the highest monthly trip volume in the available period.

**Important context:** These records cover April–December 2020, during the COVID-19 period. This nine-month sample cannot establish a full-year seasonal pattern or be treated as representative of normal years. The observations are descriptive and do not establish why customers choose a membership type.

## Business questions to investigate

1. Do casual riders take longer trips than annual members?
2. Are annual members more active on weekdays?
3. Do casual riders show stronger weekend or seasonal usage?
4. Which bike types are most popular within each customer group?
5. At what times of day does each customer group use the service most?

## Recommendations to evaluate

Once the latest analysis outputs have been reviewed, potential strategies to test may include:

- Weekend-focused membership campaigns for frequent casual riders.
- Seasonal promotions during periods of high casual-rider activity.
- Messaging that compares the value of an annual membership with repeated casual trips.

Recommendations should be supported by the actual results and, where possible, tested through measurable campaigns. The project does not assume that observed ride patterns alone prove why a customer chooses a particular membership.

## Dashboard preview

![Cyclistic Customer Behavior Analysis Dashboard](Tableau/Dashboard.png)

## Limitations and next steps

- The source trip CSVs are not stored in this repository; users must download them separately.
- The analysis describes trip behavior and does not include customer demographics, survey responses, or campaign conversion data.
- Ride counts and average ride duration are descriptive measures; they do not establish customer motivation or causation.
- Re-run the pipeline whenever the source data changes so that the dashboard and reported findings remain consistent.

## Author

**Theofylaktos Soilemetzidis**  
BSc Computer Science · Google Data Analytics Professional Certificate

- GitHub: [TSoile](https://github.com/TSoile)
- LinkedIn: [Profile](https://www.linkedin.com/in/theofylaktos-soilemetzidis-1122582b3/)
