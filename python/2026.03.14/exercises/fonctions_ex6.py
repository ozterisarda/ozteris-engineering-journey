# Write a function called city_country() that takes in the name 
# of a city and its country . The function should return a string formatted like this:
# "Santiago, Chile"
# Call your function with at least three city-country pairs, and print the value 
# that’s returned . 

def city_country(city, country):
    quote = city.title()+", "+country.title()
    return quote
print(city_country(city="gaziantep",country="turkey"))
print(city_country(city="london",country="united kingdom"))
print(city_country(city="tokyo",country="japan"))

    