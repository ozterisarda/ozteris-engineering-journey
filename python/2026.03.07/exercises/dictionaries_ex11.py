# Make a dictionary called cities. Use the names of three cities as 
# keys in your dictionary. Create a dictionary of information about each city and 
# include the country that the city is in, its approximate population, and one fact 
# about that city. The keys for each city’s dictionary should be something like 
# country, population, and fact. Print the name of each city and all of the infor
# mation you have stored about it. 

cities = {
    "istanbul":{
        "country":"turkey",
        "population":15750000,
        "fact":"city of 7 hills",
    },
    "new york city":{
        "country":"usa",
        "population":8480000,
        "fact":"the big apple",
    },
    "tokyo":{
        "country":"japan",
        "population":14000000,
        "fact":"the eastern capital",
    },
}
for city, city_info in cities.items():
    print("City Name: "+city.title())
    if city_info["country"] == "usa":
        print("Country: "+city_info["country"].upper())
    else:
        print("Country: "+city_info["country"].title())
    print("Population: "+str(city_info["population"]))
    print("Fact: "+city_info["fact"].title())
    print()