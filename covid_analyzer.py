
import pandas as pd


class COVIDDataAnalyzer:
    """Using To analyse the COVID-19 country records."""

    def __init__(self, data):
        self.data = data

    def get_total_cases(self):
        return self.data["cases"].sum()

    def get_total_deaths(self):
        return self.data["deaths"].sum()

    def get_country_data(self, country):
        return self.data[
            self.data["country"].str.lower() ==  country.lower()
        ]

    def get_death_rate(self):
        total_cases =  self.get_total_cases()
        total_deaths = self.get_total_deaths()   

        if total_cases == 0:
            return 0

        return (total_deaths / total_cases) * 100

