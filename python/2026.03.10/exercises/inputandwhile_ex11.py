# Write a program that polls users about their dream 
# vacation . Write a prompt similar to If you could visit one place in the world, 
# where would you go? Include a block of code that prints the results of the poll .
answers = {}
while True:
    name = input("What is your name? ")
    question = input("Where would you go for your dream vacation? ")
    another = input("Would you like the survey to go to another person as well? (Yes or No): ")
    answers[name] = question
    if another == "no":
        break
print("--- Poll results ---")
for name, question in answers.items():
    print(name+"'s dream vacation place is "+question.title()+".")