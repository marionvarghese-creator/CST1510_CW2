import streamlit as st
from app_model.schema import create_user_table
from load_data import ensure_records_loaded
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.country_comparison import CountryComparison
from app_model.covid_data_exporter import COVIDDataExporter
import plotly.express as px
from app_model.session import require_login

require_login()
st.set_page_config(page_title="Dashboard", layout="wide")


st.title("Dashboard")

conn = connect_database()

create_user_table(conn)

loaded, message = ensure_records_loaded(conn)

if not loaded:
    st.error(message)
    conn.close()
    st.stop()

df = get_all_records(conn)
conn.close()

full_df = df.copy()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
left, right = st.columns(2)

left.subheader(f"Top 10 countries by {value}")
left.bar_chart(
    df.groupby(category)[value]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

right.subheader(f"Average {value} per {category}")
right.bar_chart(
    df.groupby(category)[value].mean()
)
st.subheader(f"{value} by Country")
st.line_chart(df.set_index("country")[value])



st.subheader("Country Comparison")

comparison = CountryComparison(df)

country_list = full_df["country"].dropna().unique()

country1 = st.selectbox("Select first country", country_list)   
country2 = st.selectbox("Select second country", country_list, index=1)

if country1 != country2:
    result   =  comparison.compare_cases(country1, country2)
    st.dataframe(result)

    st.write("Death rate comparison")
    st.write(country1, comparison.get_death_rate(country1))
    st.write(country2, comparison.get_death_rate(country2))
else:
    st.warning("Please select two different countries.")

# Building an Interactive World Map
st.subheader("Interactive COVID-19 World Map")

import plotly.express as px
map_df = full_df.dropna(subset=["country", "cases"])
fig = px.choropleth(map_df,locations="country",locationmode="country names",color="cases",hover_name="country",
                    color_continuous_scale="Blues",title="COVID-19 Cases by Country",labels={"cases": "Total Cases"})
fig.update_layout(height=550)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Export COVID-19 Data")
exporter = COVIDDataExporter(full_df)
export_option = st.radio("Export Option", ["All Countries", "Country"])

if export_option == "All Countries":
    report=exporter.export_all_countries_report()
    st.download_button("Export All Countries Report", report.to_csv(index=False), 
                       file_name="all_countries_report.csv", mime="text/csv")

elif export_option == "Country":
    country = st.selectbox("Select Country", sorted(full_df["country"].dropna().unique()))
    report = exporter.export_country_report(country)
    st.download_button("Export Selected Country Report", report.to_csv(index=False), 
                           file_name=f"{country}_report.csv", mime="text/csv")
