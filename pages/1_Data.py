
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


left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)

sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)

conn.close()

