# An ice cream stand is a specific kind of restaurant . Write 
# a class called IceCreamStand that inherits from the Restaurant class you wrote 
# in Exercise 9-1 (page 166) or Exercise 9-4 (page 171) . Either version of 
# the class will work; just pick the one you like better . Add an attribute called 
# flavors that stores a list of ice cream flavors . Write a method that displays 
# these flavors . Create an instance of IceCreamStand, and call this method .

class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0
    def describe_restaurant(self):
        print("Our restaurant's name is "+self.restaurant_name.title()+" and our cuisine type is "+self.cuisine_type.title()+".")
    def open_restaurant(self):
        print("Restaurant is opened!")
    def update_number_served(self, number):
        self.number_served = number
        return number
    def increment_number_served(self, number):
        self.number_served += number
        return number
class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors = ["Apple", "Vanilla", "Lemon", "Chocolate"]):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
    def add_flavor(self, adding_flavor):
        if adding_flavor.lower().strip() not in self.flavors:
            print("Adding "+adding_flavor.title()+" flavor.")
            self.flavors.append(adding_flavor)
        else:
            print("This flavor already added.")
    def describe_flavors(self):
        print("We have;",end=" ")
        for flavor in self.flavors:
            if flavor != self.flavors[len(self.flavors)-1]:
                print(flavor.title(), end=", ")
            else:
                print(flavor.title(), end=" ")
        print("flavors.")
my_restaurant = IceCreamStand("ice cream madness", "ice cream")
my_restaurant.describe_flavors()
my_restaurant.add_flavor("cherry")
my_restaurant.describe_flavors()


    
