"""A simple interactive dashboard for the cleaned Titanic dataset."""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from preprocess import CLEAN_DATA_PATH, RAW_DATA_PATH, clean_titanic_data


st.set_page_config(page_title="Titanic Explorer", page_icon="🚢", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load the clean file, or create it from the raw file when needed."""
    if CLEAN_DATA_PATH.exists():
        return pd.read_csv(CLEAN_DATA_PATH)

    data = clean_titanic_data(pd.read_csv(RAW_DATA_PATH))
    data.to_csv(CLEAN_DATA_PATH, index=False)
    return data


data = load_data()

st.title("🚢 Titanic Passenger Explorer")
st.caption("Explore survival patterns by passenger class, sex, age, and embarkation port.")

with st.sidebar:
    st.header("Filters")
    selected_classes = st.multiselect(
        "Passenger class",
        options=sorted(data["passenger_class"].unique()),
        default=sorted(data["passenger_class"].unique()),
        format_func=lambda value: f"Class {value}",
    )
    selected_sexes = st.multiselect(
        "Sex",
        options=sorted(data["sex"].unique()),
        default=sorted(data["sex"].unique()),
    )
    age_min, age_max = int(data["age"].min()), int(data["age"].max())
    selected_age = st.slider("Age range", age_min, age_max, (age_min, age_max))

filtered = data[
    data["passenger_class"].isin(selected_classes)
    & data["sex"].isin(selected_sexes)
    & data["age"].between(selected_age[0], selected_age[1])
].copy()

if filtered.empty:
    st.warning("No passengers match these filters. Try widening your selection.")
    st.stop()

total_passengers = len(filtered)
survivors = int(filtered["survived"].sum())
survival_rate = filtered["survived"].mean() * 100
average_age = filtered["age"].mean()

metric_1, metric_2, metric_3, metric_4 = st.columns(4)
metric_1.metric("Passengers", f"{total_passengers:,}")
metric_2.metric("Survivors", f"{survivors:,}")
metric_3.metric("Survival rate", f"{survival_rate:.1f}%")
metric_4.metric("Average age", f"{average_age:.1f}")

st.divider()
left, right = st.columns(2)

survival_by_sex = (
    filtered.groupby("sex", as_index=False)["survived"].mean()
    .assign(survival_rate=lambda frame: frame["survived"] * 100)
)
sex_chart = (
    alt.Chart(survival_by_sex)
    .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
    .encode(
        x=alt.X("sex:N", title="Sex"),
        y=alt.Y("survival_rate:Q", title="Survival rate (%)", scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("sex:N", legend=None, scale=alt.Scale(range=["#4C78A8", "#F58518"])),
        tooltip=[alt.Tooltip("sex:N", title="Sex"), alt.Tooltip("survival_rate:Q", format=".1f")],
    )
    .properties(title="Survival rate by sex", height=330)
)
left.altair_chart(sex_chart, use_container_width=True)

survival_by_class = (
    filtered.groupby("passenger_class", as_index=False)["survived"].mean()
    .assign(survival_rate=lambda frame: frame["survived"] * 100)
)
class_chart = (
    alt.Chart(survival_by_class)
    .mark_bar(color="#54A24B", cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
    .encode(
        x=alt.X("passenger_class:O", title="Passenger class"),
        y=alt.Y("survival_rate:Q", title="Survival rate (%)", scale=alt.Scale(domain=[0, 100])),
        tooltip=[
            alt.Tooltip("passenger_class:O", title="Class"),
            alt.Tooltip("survival_rate:Q", format=".1f"),
        ],
    )
    .properties(title="Survival rate by class", height=330)
)
right.altair_chart(class_chart, use_container_width=True)

age_chart = (
    alt.Chart(filtered)
    .mark_bar(opacity=0.8)
    .encode(
        x=alt.X("age:Q", bin=alt.Bin(maxbins=18), title="Age"),
        y=alt.Y("count():Q", title="Passengers"),
        color=alt.Color(
            "survived:N",
            title="Survived",
            scale=alt.Scale(domain=[0, 1], range=["#E45756", "#54A24B"]),
        ),
        tooltip=["count():Q"],
    )
    .properties(title="Age distribution by survival outcome", height=350)
)
st.altair_chart(age_chart, use_container_width=True)

with st.expander("View filtered passenger data"):
    display_columns = [
        "passenger_id",
        "name",
        "sex",
        "age",
        "passenger_class",
        "fare",
        "embarked",
        "survived",
    ]
    st.dataframe(filtered[display_columns], use_container_width=True, hide_index=True)
