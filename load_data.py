from pathlib import Path
from turtle import st

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file
import sqlite3
from load_data import ensure_records_loaded

from fetch_data import (
    URL, PARAMS, RECORDS_KEY,
    get_data, make_table, tidy_data, save_data
)

DATA_FOLDER = Path(__file__).parent / "DATA"


def ensure_records_loaded(conn):
    """Load COVID-19 records if the database is empty."""

    try:
        if count_records(conn) > 0:
            return True, "COVID-19 records are already available."
    except sqlite3.OperationalError:
        pass

    data = get_data(URL, PARAMS)

    if data is None:
        return False, "Could not download COVID-19 data."

    try:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)

        if table.empty:
            return False, "The downloaded dataset is empty."

        save_data(table, DATA_FOLDER / "raw.csv")
        load_csv(conn, DATA_FOLDER / "raw.csv")

        return True, f"Loaded {count_records(conn)} COVID-19 records."

    except Exception as error:
        return False, f"Could not load records: {error}"

if __name__ == "__main__":
    conn = connect_database()
    create_user_table(conn)
    loaded, message = ensure_records_loaded(conn)

if not loaded:
    st.warning(message)

    csv_file = DATA_FOLDER / "raw.csv"
    if csv_file.exists():
        load_csv(conn, csv_file)
        print(f"Loaded {count_records(conn)} rows into the records table.")
    else:
        print("DATA/raw.csv not found - run fetch_data.py first.")

    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    conn.close()