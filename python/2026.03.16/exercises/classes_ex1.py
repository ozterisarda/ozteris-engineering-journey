# Make a class called Restaurant . The __init__() method for 
# Restaurant should store two attributes: a restaurant_name and a cuisine_type . 
# Make a method called describe_restaurant() that prints these two pieces of 
# information, and a method called open_restaurant() that prints a message indi
# cating that the restaurant is open .
# Make an instance called restaurant from your class . Print the two attri
# butes individually, and then call both methods . 

class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print("Our restaurant's name is "+self.restaurant_name.title()+" and our cuisine type is "+self.cuisine_type.title()+".")
    def open_restaurant(self):
        print("Restaurant is opened!")
restaurant_1 = Restaurant("Sushico", "Japanese")
restaurant_1.describe_restaurant()
restaurant_1.open_restaurant()