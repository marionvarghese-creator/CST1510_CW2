
class CountryComparison:

    def __init__(self, data):
        self.data = data

    def compare_cases(self, country1, country2):
        selected = self.data[
            self.data["country"].isin([country1, country2])
        ]

        return selected[["country", "cases"]]

    def compare_deaths(self, country1, country2):
        selected   =   self.data[
            self.data["country"].isin([country1, country2])
        ]

        return selected[["country", "deaths"]]

    def get_death_rate(self, country):
        selected = self.data[
            self.data["country"] == country
        ]

        if selected.empty:
            return None

        cases = selected["cases"].iloc[0]
        deaths = selected["deaths"].iloc[0] 

        if cases == 0:
            return 0

        return (deaths / cases) * 100

