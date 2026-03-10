# Write different versions of either Exercise 7-4 or Exercise 7-5 
# that do each of the following at least once:
# •	Use a conditional test in the while statement to stop the loop .
# •	Use an active variable to control how long the loop runs .
# •	Use a break statement to exit the loop when the user enters a 'quit' value . 

active = True
while active == True:
    message = input("Please enter your pizza toppings: ")
    if message != "quit":
        print("We are adding a "+message.title()+" to your pizza!")
    else:
        active = False