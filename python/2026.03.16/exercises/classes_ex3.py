# Make a class called User . Create two attributes called first_name 
# and last_name, and then create several other attributes that are typically stored 
# in a user profile . Make a method called describe_user() that prints a summary 
# of the user’s information . Make another method called greet_user() that prints 
# a personalized greeting to the user .
# Create several instances representing different users, and call both methods 
# for each user . 

class User():
    def __init__(self, first_name, last_name, age, country):
        self.first_name = first_name
        self.last_name = last_name 
        self.age = age
        self.country = country
    def describe_user(self):
        full_name = self.first_name+" "+self.last_name
        print("My name is "+full_name.title()+"."+" I'm "+str(self.age)+" years old and I'm from "+self.country.title()+".")
    def greet_user(self):
        print("- Welcome, "+self.first_name.title()+"!")
user_1 = User("arda", "özteriş", 18, "turkey")
user_2 = User("Lucy", "Black", 45, "united kingdom")
user_3 = User("Eric", "Blitzkrieg", 7, "germany")
users = {user_1,user_2,user_3}

for user in users:
    user.describe_user()
    user.greet_user()
    print()