"""
country.py - one country's COVID figures.
"""


class Country:
    def __init__(self, name, continent, cases, deaths, population):
        self.name = name
        self.continent = continent
        self.cases = cases
        self.deaths = deaths
        self.population = population

    def death_rate(self):
        """Deaths as a percentage of cases."""
        if self.cases == 0:
            return 0
        return round(self.deaths / self.cases * 100, 2)

    def cases_per_1000(self):
        """Cases for every 1,000 people."""
        if self.population == 0:
            return 0
        return round(self.cases / self.population * 1000, 2)