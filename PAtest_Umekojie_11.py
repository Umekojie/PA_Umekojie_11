"""City, Country, Population test
Josephine Cattell
This program will test for city and country then test for city, country and pouplation.\
4/2/2026"""

from PA_Umekojie_11 import city_country, city_country_population

def test_city_country():
    formatted_city_country = city_country('santiago', 'chile')
    assert formatted_city_country == 'santiago, chile'

def test_city_country_population():
    formatted_city_country_population = city_country_population('santiago', 'chile', population=5000000)
    assert formatted_city_country_population == 'Santiago, Chile - population 5000000'