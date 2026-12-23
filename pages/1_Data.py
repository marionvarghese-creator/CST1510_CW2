
import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login
from app_model.schema import create_user_table
from load_data import ensure_records_loaded
from covid_analyzer import COVIDDataAnalyzer

st.set_page_config(page_title="Data", layout="wide")

require_login()

st.title("Data")

conn = connect_database()

# Make sure the database tables exist
create_user_table(conn)

# Load COVID-19 records if the database is empty
loaded, message = ensure_records_loaded(conn)

if not loaded:
    st.warning(message)
    conn.close()
    st.stop()

try:
    df = get_all_records(conn)
except Exception as error:
    st.error(f"Could not retrieve records: {error}")
    conn.close()
    st.stop()

# Create the COVID data analyzer
analyzer = COVIDDataAnalyzer(df)

# Display metrics
st.subheader("COVID-19 Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Cases", f"{analyzer.get_total_cases():,}")
col2.metric("Total Deaths", f"{analyzer.get_total_deaths():,}")
col3.metric("Death Rate", f"{analyzer.get_death_rate():.2f}%")


# Search and Sort Records

# Search and Sort Records
st.subheader("Search and Sort Records")

left, right = st.columns([1, 2])

search_column = left.selectbox("Search in column",get_columns(conn))

# Country 
if search_column == "country":
    options = sorted(df["country"].dropna().unique().tolist())
    search_text = right.selectbox("Contains",options)
    df = df[df["country"].astype(str).str.casefold()== str(search_text).casefold()]

# Continent 
elif search_column == "continent":
    options = sorted(df["continent"].dropna().unique().tolist())

    search_text = right.selectbox("Contains",options)

    df = df[df["continent"].astype(str).str.casefold()== str(search_text).casefold()]

# Numerical search
elif search_column in ["cases", "deaths", "population"]:

    search_type = right.selectbox("Search type",["Exact value", "Between"])

    if search_type == "Exact value":

        search_text = right.number_input("Exact value",min_value=0,step=1)
        df = df[df[search_column] == search_text]

    else:
        min_value = int(df[search_column].min())
        max_value = int(df[search_column].max())

        col1, col2 = right.columns(2)

        lower_value = col1.number_input("Minimum value",min_value=0,value=min_value,step=1)

        upper_value = col2.number_input("Maximum value",min_value=0, value=max_value, step=1)

        if lower_value <= upper_value:
            df = df[(df[search_column] >= lower_value) &(df[search_column] <= upper_value)]
        else:
            st.error("Minimum value cannot be greater than maximum value.")

else:
    search_text = right.text_input("Contains")

    if search_text:
        df = df[df[search_column].astype(str).str.contains(search_text,case=False,na=False)]

# Sort records
sort_column = st.selectbox("Sort by", df.columns)

largest_first = st.checkbox("Largest first",value=True)

df = df.sort_values(sort_column,ascending=not largest_first)

# Display results
st.caption(f"Showing {len(df)} records")
st.dataframe(df,hide_index=True,use_container_width=True)
conn.close()