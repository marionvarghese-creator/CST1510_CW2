import pandas as pd
import streamlit as st
from app_model.schema import create_user_table
from load_data import ensure_records_loaded
from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record

from app_model.session import require_login

require_login()

st.title("Manage the data")

conn = connect_database()

create_user_table(conn)

loaded, message = ensure_records_loaded(conn)

if not loaded:
    st.error(message)
    conn.close()
    st.stop()

df = get_all_records(conn)

if df.empty:
    st.info("The database is empty.")
    conn.close()
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])


with add_tab:
    continents = sorted(df["continent"].dropna().unique().tolist())
    with st.form("add_form"):

        # Select continent
        continent = st.selectbox( "Select continent",continents)

        # Enter country manually
        country = st.text_input("Enter country name")

        # Enter COVID statistics
        cases = st.number_input("Cases", min_value=0, step=1)
        deaths = st.number_input("Deaths", min_value=0, step=1)
        population = st.number_input("Population", min_value=0, step=1)

        if st.form_submit_button("Add row"):

            country = country.strip()

            if not country:
                st.warning("Please enter a country name.")

            elif df["country"].str.casefold().eq(country.casefold()).any():
                st.error("This country already exists")
            else:
                values = {"country": country,"continent": continent,"cases": cases,"deaths": deaths,"population": population}
                add_record(conn, values)
                st.success(f"{country} added successfully")



    
with edit_tab:

    # Select continent
    continents = sorted(
        df["continent"].dropna().unique().tolist()
    )

    selected_continent = st.selectbox(
        "Select continent",
        continents,
        key="edit_continent"
    )

    # Filter countries based on selected continent
    countries = sorted(
        df.loc[
            df["continent"] == selected_continent,
            "country"
        ].dropna().unique().tolist()
    )

    selected_country = st.selectbox(
        "Select country",
        countries,
        key="edit_country"
    )

    # Automatically find the row_id
    record = df[
        (df["continent"] == selected_continent) &
        (df["country"] == selected_country)
    ]

    if not record.empty:

        row_id = int(record.iloc[0]["row_id"])

        st.info(f"Row ID: {row_id}")

        # Select column to edit
        column = st.selectbox(
            "Column to change",
            ["cases", "deaths", "population"],
            key="edit_col"
        )

        # Display current value
        current_value = record.iloc[0][column]

        st.write(f"Current value: {current_value}")

        new_value = st.number_input(
            "Enter new value",
            min_value=0,
            value=int(current_value),
            step=1,
            key="edit_number"
        )

        if st.button("Save change"):

            if update_record(
                conn, row_id, column, new_value
            ):
                st.success(
                    f"{selected_country} updated successfully!"
                )
            else:
                st.error("Update failed.")



    
with delete_tab:

    # Select continent
    continents = sorted(
        df["continent"].dropna().unique().tolist()
    )

    selected_continent = st.selectbox(
        "Select continent",
        continents,
        key="delete_continent"
    )

    # Filter countries based on selected continent
    countries = sorted(
        df.loc[
            df["continent"] == selected_continent,
            "country"
        ].dropna().unique().tolist()
    )

    selected_country = st.selectbox(
        "Select country",
        countries,
        key="delete_country"
    )

    # Find the selected record
    record = df[
        (df["continent"] == selected_continent) &
        (df["country"] == selected_country)
    ]

    if not record.empty:

        # Automatically retrieve row ID
        row_id = int(record.iloc[0]["row_id"])

        st.info(f"Row ID: {row_id}")

        st.write(f"Selected country: **{selected_country}**")

        # Ask for confirmation
        sure = st.checkbox(
            "Yes, I want to delete this record",
            key="delete_confirm"
        )

        if st.button("Delete row", disabled=not sure):

            if delete_record(conn, row_id):
                st.success(
                    f"{selected_country} deleted successfully!"
                )
                st.rerun()
            else:
                st.error("Delete failed.")


conn.close()