# An administrator is a special kind of user . Write a class called 
# Admin that inherits from the User class you wrote in Exercise 9-3 (page 166) 
# or Exercise 9-5 (page 171) . Add an attribute, privileges, that stores a list 
# of strings like "can add post", "can delete post", "can ban user", and so on . 
# Write a method called show_privileges() that lists the administrator’s set of 
# privileges . Create an instance of Admin, and call your method .

class User():
    def __init__(self, first_name, last_name, age, country):
        self.first_name = first_name
        self.last_name = last_name 
        self.age = age
        self.country = country
        self.login_attempts = 0
    def describe_user(self):
        full_name = self.first_name+" "+self.last_name
        print("My name is "+full_name.title()+"."+" I'm "+str(self.age)+" years old and I'm from "+self.country.title()+".")
    def greet_user(self):
        print("- Welcome, "+self.first_name.title()+"!")
    def increment_login_attempts(self):
        if self.login_attempts < 3:
            self.login_attempts += 1
        else:
            print("Too many login attempts in a row. Please try again later.")
    def reset_login_attempts(self):
        self.login_attempts = 0

class Admin(User):
    def __init__(self, first_name, last_name, age, country, privileges=["can add post", "can delete post", "can ban user"]):
        super().__init__(first_name, last_name, age, country)
        self.privileges = privileges
    def show_privileges(self):
        print("Admins",end=" ")
        for privilege in self.privileges:
            if privilege is not self.privileges[len(self.privileges)-1]:
                print(privilege,end=", ")
            else:
                print(privilege,end=".")
user_1 = Admin("arda", "özteriş", 19, "turkey")
user_1.show_privileges()
           
