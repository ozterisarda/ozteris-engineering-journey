# Write different versions of either Exercise 7-4 or Exercise 7-5 
# that do each of the following at least once:
# •	Use a conditional test in the while statement to stop the loop .
# •	Use an active variable to control how long the loop runs .
# •	Use a break statement to exit the loop when the user enters a 'quit' value . 

while True:
    age = input("Welcome. How old are you? ")
    if age == "quit":
        break
    age = int(age)
    if age <= 3:
        print("Your ticket is free.")
    elif 3 < age <= 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")
    