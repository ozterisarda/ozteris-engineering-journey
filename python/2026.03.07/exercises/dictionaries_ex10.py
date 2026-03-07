# Modify your program from Exercise 6-2 (page 102) so 
# each person can have more than one favorite number. Then print each person’s 
# name along with their favorite numbers.

fav_numbers = {
    "arda": [2,10,95],
    "enes": [14,71,95],
    "messi": [10,45,91],
    "joel": [6,7,65],
    "tuğkan": [1,2,9],
}

for name, numbers in fav_numbers.items():
    print(name.title()+"'s favorite numbers are: ")
    for number in numbers:
        print(number,end=",")
    print()