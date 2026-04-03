"""City, Country, Population 
Josephine Cattell
This program will test for city and country then test for city, country and pouplation.\
4/2/2026"""

def city_country(city, country):
    return f"{city}, {country}"
def city_country_population(city, country, population=''):
    if population:
        output = f"{city.title()}, {country.title()} - population {population}"
    else:
        output = f"{city.title()}, {country.title()}"
    return output