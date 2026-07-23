# Titanic Data Cleaning and Visual Analysis

This Python project converts the raw Titanic passenger data into a clean, analysis-ready dataset. It also includes an executed Jupyter notebook, exported charts, and an interactive Streamlit dashboard.

## Problem Statement

Raw datasets commonly contain missing values, inconsistent column names, unsuitable data types, and duplicate records. These issues can make analysis unreliable and visualizations difficult to interpret.

The goal of this project is to:

- Inspect and clean the raw Titanic dataset.
- Handle missing values without unnecessarily discarding records.
- Remove duplicate records.
- Standardize column names and convert data types.
- Prepare a clean dataset for further analysis.
- Explore survival patterns with charts and an interactive dashboard.

This is a descriptive analysis project. The observed relationships should not be interpreted as proof that a particular feature directly caused survival.

## Dataset Details

The dataset contains information about **891 passengers** aboard the Titanic.
The original file has **12 columns**:

| Column | Description |
| --- | --- |
| `PassengerId` | Unique passenger identifier |
| `Survived` | Survival outcome: 0 = no, 1 = yes |
| `Pclass` | Ticket class: 1 = first, 2 = second, 3 = third |
| `Name` | Passenger name |
| `Sex` | Passenger sex |
| `Age` | Passenger age in years |
| `SibSp` | Number of siblings or spouses aboard |
| `Parch` | Number of parents or children aboard |
| `Ticket` | Ticket number |
| `Fare` | Passenger fare |
| `Cabin` | Cabin number |
| `Embarked` | Port of embarkation: C, Q, or S |

### Initial data-quality findings

- `Age`: 177 missing values
- `Cabin`: 687 missing values
- `Embarked`: 2 missing values
- Exact duplicate rows: 0
- Duplicate passenger IDs: 0

The raw source is preserved at `dataset/titanic-data.csv`. The processed output is saved as `dataset/titanic_clean.csv`.

## Approach

### 1. Data cleaning and preprocessing

The reproducible cleaning pipeline is implemented in `preprocess.py`:

1. Rename columns to consistent `snake_case` names.
2. Remove exact duplicates and repeated passenger IDs.
3. Normalize text fields such as sex and embarkation port.
4. Fill missing ages using the median for passengers in the same class and sex group, with the overall median as a fallback.
5. Fill missing embarkation ports with the most frequent value.
6. Replace missing cabin values with `Unknown`. This preserves the rows because most cabin values are unavailable.
7. Convert identifiers and counts to integers, measurements to floating-point values, and suitable text columns to categorical values.
8. Add three simple analysis features:
   - `family_size`: passenger plus relatives aboard
   - `is_alone`: whether the passenger travelled without listed family
   - `age_group`: child, teen, young adult, adult, or senior

### 2. Visual analysis

The executed `Data Preprocessing on Titanic Data.ipynb` explores:

- Overall survival counts
- Survival rate by sex
- Survival rate by passenger class
- Passenger age distribution by survival outcome

### 3. Interactive dashboard

`dashboard.py` provides a Streamlit dashboard with:

- Filters for passenger class, sex, and age
- Passenger, survivor, survival-rate, and average-age metrics
- Survival comparisons by sex and passenger class
- An age-distribution chart
- A filterable passenger table

## Screenshots

### Dashboard overview

The main dashboard summarizes the dataset and compares survival rates by sex and
passenger class.

![Titanic dashboard overview](screenshots/dashboard.png)

### Age distribution

This view compares the passenger age distribution for survivors and
non-survivors.

![Passenger age distribution](screenshots/distribution.png)

### Filtered passenger data

The expandable table makes it possible to inspect the passenger records that
match the selected dashboard filters.

![Filtered Titanic passenger data](screenshots/filteredData.png)

## Results

The cleaning pipeline produced an analysis-ready dataset with:

- **891 rows**
- **15 columns**, including the three derived features
- **0 missing values**
- **0 duplicate passenger IDs**

### Main analytical findings

- **342 of 891 passengers survived**, an overall survival rate of **38.4%**.
- Female passengers had a **74.2%** survival rate, compared with **18.9%** for male passengers.
- First-class passengers had the highest survival rate at approximately **63.0%**.
- Second-class passengers had a survival rate of approximately **47.3%**.
- Third-class passengers had the lowest survival rate at approximately **24.2%**.
- Age distributions for survivors and non-survivors overlap considerably, so age shows a less distinct relationship with survival than sex or class.

## Project Structure

```text
.
|-- charts/
|   |-- 01_survival_counts.png
|   |-- 02_survival_by_sex.png
|   |-- 03_survival_by_class.png
|   `-- 04_age_distribution.png
|-- dataset/
|   |-- titanic-data.csv
|   `-- titanic_clean.csv
|-- screenshots/
|   |-- dashboard.png
|   |-- distribution.png
|   `-- filteredData.png
|-- Data Preprocessing on Titanic Data.ipynb
|-- dashboard.py
|-- preprocess.py
|-- requirements.txt
`-- README.md
```

## Running the Project

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Generate or refresh the cleaned dataset:

```powershell
python preprocess.py
```

Open the notebook:

```powershell
jupyter notebook "Data Preprocessing on Titanic Data.ipynb"
```

Start the interactive dashboard:

```powershell
streamlit run dashboard.py
```
