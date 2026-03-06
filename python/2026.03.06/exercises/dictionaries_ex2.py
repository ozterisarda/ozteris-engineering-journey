# Use a dictionary to store people’s favorite numbers. 
# Think of five names, and use them as keys in your dictionary. Think of a favorite 
# number for each person, and store each as a value in your dictionary. Print 
# each person’s name and their favorite number. For even more fun, poll a few 
# friends and get some actual data for your program. 

fav_numbers = {
    "Arda": 2,
    "Enes": 14,
    "Messi": 10,
    "Joel": 6,
    "Tuğkan": 1,
}
numbers = {
    "2": "two",
    "14": "fourteen",
    "10": "ten",
    "6": "six",
    "1": "one",
}

print("Arda's favorite number is "+numbers[str(fav_numbers["Arda"])]+".")
print("Enes's favorite number is "+numbers[str(fav_numbers["Enes"])]+".")
print("Messi's favorite number is "+numbers[str(fav_numbers["Messi"])]+".")
print("Joel's favorite number is "+numbers[str(fav_numbers["Joel"])]+".")
print("Tuğkan's favorite number is "+numbers[str(fav_numbers["Tuğkan"])]+".")
