class COVIDDataExporter:

    def __init__(self, data):
        self.data = data

    def export_country_report(self, country):
        report = self.data[self.data["country"] == country]
        return report[["continent", "country", "population", "cases", "deaths"]]

    def export_all_countries_report(self):
        return self.data[["continent", "country", "population", "cases", "deaths"]]