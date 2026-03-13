# Write a function called describe_city() that accepts the name of 
# a city and its country . The function should print a simple sentence, such as 
# Reykjavik is in Iceland . Give the parameter for the country a default value . 
# Call your function for three different cities, at least one of which is not in the 
# default country . 

def describe_city(city, country="turkey"):
    """Print a 'some city in some country' coute."""
    print(city.title()+" is in "+country.title()+".")
describe_city("istanbul")
describe_city(city="ankara")
describe_city(country="united states",city="new york city")

