# Write a loop that prompts the user to enter a series of 
# pizza toppings until they enter a 'quit' value . As they enter each topping, 
# print a message saying you’ll add that topping to their pizza .

message = ""
while message != "quit":
    message = input("Please enter your pizza toppings: ")
    if message != "quit":
        print("We are adding a "+message.title()+" to your pizza!")