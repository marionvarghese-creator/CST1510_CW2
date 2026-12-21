<div align="center">

# CST1510 - COVID DATA APP

**This project is a python based web application that allows users to explore, analyse and manage COVID-19 statistics from different countries using streamlit dashboard**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)


## About

The application retrieves COVID -19 Statistics from the disease.sh API, processes the information using Pandas and stores the records in SQLite database. Users can register , log in, explore country level statistics, view visualizations and manage records


## Features

- **Secure authentication** – user registration and login with bcrypt-hashed passwords and session management.
- **SQLite database** – store and manage COVID-19 records with full CRUD operations using parameterised SQL queries.
- **COVID-19 data page** – explore country-level statistics using filters, metrics and interactive charts.
- **Interactive dashboard** – visualise global COVID-19 cases using an interactive Plotly world map.
- **Country comparison** – compare reported COVID-19 cases and deaths between two countries using the `CountryComparison` class.
- **CSV report exporter** – generate downloadable country-specific and all-country reports using the `COVIDDataExporter` class.
- **AI chat assistant** – ask questions about COVID-19 data using Groq AI through the OpenAI-compatible API.
- **External data integration** – retrieve COVID-19 statistics from the disease.sh API, process them using Pandas and load them into SQLite.
- **Record management** – add, view, update and delete COVID-19 records through the Streamlit interface.
- **Automated testing** – use Pytest to test application functionality.




## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web App | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data Processing | Pandas |
| Data Retrieval | Requests, disease.sh API |
| Visualisation | Plotly, Matplotlib |
| AI | Groq, OpenAI Python Client |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |
| Development | Jupyter Notebook, IPykernel |



**Prerequisites:** Python 3.11+, Git and a Groq API key for the AI assistant.


## Getting Started

**Prerequisites:** Python 3.11+, Git and a Groq API key.

### Installation

```bash
git clone https://github.com/marionvarughese-creator/CST1510_CW2.git
cd CST1510_CW2

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt

python fetch_data.py
python load_data.py

streamlit run main.py
```


### Configuration

The AI Assistant requires an API key which is stored in `.streamlit/secrets.toml`. **Not to commit**
```toml
API_KEY = "your-key-here"
```
## Usage

1. **Register** a new account and **log in** securely.
2. Explore and filter COVID-19 statistics on the **Data** page.
3. View interactive charts, the world map and country comparisons on the **Dashboard**.
4. Add, update, view and delete records on the **Manage** page.
5. Use the **Ask AI** page to ask questions about COVID-19 data.
6. Export country-specific or complete COVID-19 reports as CSV files.



## Project Structure

## Project Structure

```text
CST1510_CW2/
│
├── .devcontainer/              # Development container settings
│
├── .streamlit/                 # Streamlit configuration
│   ├── config.toml             # Application theme
│   └── secrets.toml.example    # Example secrets configuration
│
├── app_model/                  # Application logic
│   ├── __init__.py
│   ├── ai.py                   # AI assistant integration
│   ├── country_comparison.py   # Country comparison class
│   ├── covid_data_exporter.py  # CSV report exporter class
│   ├── db.py                   # Database connection
│   ├── records.py              # Database CRUD operations
│   ├── schema.py               # Database table definitions
│   ├── session.py              # Login session management
│   └── users.py                # User account operations
│
├── DATA/                       # Application data
│   ├── raw.csv                 # COVID-19 dataset
│   ├── app.db                  # SQLite database
│   └── users.txt               # User migration file
│
├── pages/                      # Streamlit application pages
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
│
├── tests/                      # Automated tests
│   └── test_project.py
│
├── auth.py                     # Authentication functionality
├── covid_analyzer.py           # COVID-19 analysis functionality
├── fetch_data.py               # Downloads external data
├── load_data.py                # Loads CSV data into SQLite
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
└── .gitignore                  # Excluded files
```



## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

This application is deployed using **Streamlit Community Cloud**:
https://cst1510cw2-marionvarughese-covid-data-app.streamlit.app/


## Author
**Marion Varughese** · Student ID:- M01143440 · [GitHub](https://github.com/marionvarghese-creator)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data Source:** [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** Python, Pandas, Streamlit, Requests, bcrypt, Plotly and Pytest.
- **AI Integration:** Groq API using the OpenAI-compatible Python client.
- **Generative AI:** ChatGPT was used for understanding programming concepts, debugging assistance and identifying code errors.
