<div align="center">

# CST1510 - COVID DATA APP

**This project is a python based web application that allows users to explore, analyse and manage COVID-19 statistics from different countries using streamlit dashboard**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)


## About

The application retrieves COVID -19 Statistics from the disease.sh API, processes the information using Pandas and stores the records in SQLite database. Users can register , log in, explore country level statistics, view visualizations and manage records

The application is designed to make COVID-19 information more organised, accessible and easier to understand for the general public.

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

### Installation

**1. Clone the repository**

    git clone https://github.com/marionvarghese-creator/CST1510_CW2.git
    cd CST1510_CW2

**2. Create a virtual environment**

    python -m venv .venv

**3. Activate the virtual environment**

Windows:

    .venv\Scripts\activate

macOS / Linux:

    source .venv/bin/activate

**4. Install dependencies**

    pip install -r requirements.txt

**5. Collect and load COVID-19 data**

    python fetch_data.py
    python load_data.py

**6. Run the application**

    streamlit run main.py

## Configuration

The Ask AI feature requires a Groq API key.

Create a file named `secrets.toml` inside the `.streamlit` folder:

    AI_API_KEY = "your-api-key"

Replace the example value with your own API key.

**Important:** Never upload your actual API key or `secrets.toml` file to GitHub. Keep it excluded through `.gitignore`.

For Streamlit Community Cloud, add the secret through the application's settings.

## Usage

1. **Register** a new account and **log in** securely.
2. Explore and filter COVID-19 statistics on the **Data** page.
3. View interactive charts, the world map and country comparisons on the **Dashboard**.
4. Add, update, view and delete records on the **Manage** page.
5. Use the **Ask AI** page to ask questions about COVID-19 data.
6. Export country-specific or complete COVID-19 reports as CSV files.



## Project Structure
<img width="361" height="707" alt="image" src="https://github.com/user-attachments/assets/e1678ab3-b057-4799-a222-8e9291087adc" />


## Testing

The application uses Pytest to test important functionality, including:

- User registration and login.
- Incorrect password handling.
- Duplicate username prevention.
- Password hashing.
- Adding, updating and deleting records.
- Database operations.

Run the tests using:

    pytest -v

## Security

- Passwords are hashed and salted using bcrypt.
- Parameterised SQL queries help prevent SQL injection.
- API keys are stored in `.streamlit/secrets.toml` and excluded from GitHub.
- Protected pages check authentication using `st.session_state`.

## Deployment

This application is deployed using **Streamlit Community Cloud**:


## Author
**Marion Varughese** · Student ID:- M01143440 · [GitHub](https://github.com/marionvarghese-creator)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data Source:** [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** Python, Pandas, Streamlit, Requests, bcrypt, Plotly and Pytest.
- **AI Integration:** Groq API using the OpenAI-compatible Python client.
- **Generative AI:** ChatGPT was used for understanding programming concepts, debugging assistance and identifying code errors.
