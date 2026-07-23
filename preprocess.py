"""Clean the Titanic dataset and save an analysis-ready CSV."""

from pathlib import Path

import pandas as pd


RAW_DATA_PATH = Path("dataset/titanic-data.csv")
CLEAN_DATA_PATH = Path("dataset/titanic_clean.csv")

COLUMN_NAMES = {
    "PassengerId": "passenger_id",
    "Survived": "survived",
    "Pclass": "passenger_class",
    "Name": "name",
    "Sex": "sex",
    "Age": "age",
    "SibSp": "siblings_spouses",
    "Parch": "parents_children",
    "Ticket": "ticket",
    "Fare": "fare",
    "Cabin": "cabin",
    "Embarked": "embarked",
}


def clean_titanic_data(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw Titanic data."""
    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip()
    cleaned = cleaned.rename(columns=COLUMN_NAMES)

    # Remove exact duplicate records and repeated passenger IDs.
    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned.drop_duplicates(subset="passenger_id", keep="first")

    # Normalize text before filling missing values.
    text_columns = ["name", "sex", "ticket", "cabin", "embarked"]
    for column in text_columns:
        cleaned[column] = cleaned[column].astype("string").str.strip()

    cleaned["sex"] = cleaned["sex"].str.lower()
    cleaned["embarked"] = cleaned["embarked"].str.upper()

    # Age is better estimated within similar passenger groups than globally.
    group_medians = cleaned.groupby(
        ["passenger_class", "sex"], observed=True
    )["age"].transform("median")
    cleaned["age"] = cleaned["age"].fillna(group_medians)
    cleaned["age"] = cleaned["age"].fillna(cleaned["age"].median())
    cleaned["embarked"] = cleaned["embarked"].fillna(
        cleaned["embarked"].mode().iloc[0]
    )

    # Most cabin values are absent, so retain the information as "Unknown".
    cleaned["cabin"] = cleaned["cabin"].fillna("Unknown")

    # Explicit, suitable data types.
    integer_columns = [
        "passenger_id",
        "survived",
        "passenger_class",
        "siblings_spouses",
        "parents_children",
    ]
    for column in integer_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="raise").astype("int64")
    cleaned["age"] = pd.to_numeric(cleaned["age"], errors="coerce").astype("float64")
    cleaned["fare"] = pd.to_numeric(cleaned["fare"], errors="coerce").astype("float64")
    cleaned["sex"] = cleaned["sex"].astype("category")
    cleaned["embarked"] = cleaned["embarked"].astype("category")

    # Small, useful features for analysis and the dashboard.
    cleaned["family_size"] = (
        cleaned["siblings_spouses"] + cleaned["parents_children"] + 1
    ).astype("int64")
    cleaned["is_alone"] = (cleaned["family_size"] == 1).astype("int64")
    cleaned["age_group"] = pd.cut(
        cleaned["age"],
        bins=[0, 12, 18, 35, 60, float("inf")],
        labels=["Child", "Teen", "Young adult", "Adult", "Senior"],
        include_lowest=True,
    )

    return cleaned.sort_values("passenger_id").reset_index(drop=True)


def main() -> None:
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_DATA_PATH}")

    raw_data = pd.read_csv(RAW_DATA_PATH)
    cleaned_data = clean_titanic_data(raw_data)
    CLEAN_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned_data.to_csv(CLEAN_DATA_PATH, index=False)

    print(f"Raw rows: {len(raw_data):,}")
    print(f"Clean rows: {len(cleaned_data):,}")
    print(f"Duplicate rows removed: {len(raw_data) - len(cleaned_data):,}")
    print(f"Missing values remaining: {int(cleaned_data.isna().sum().sum()):,}")
    print(f"Saved cleaned data to: {CLEAN_DATA_PATH}")


if __name__ == "__main__":
    main()
