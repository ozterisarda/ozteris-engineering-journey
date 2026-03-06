# Use the code in favorite_languages.py (page 104).
# •	Make a list of people who should take the favorite languages poll. Include 
# some names that are already in the dictionary and some that are not. 
# •	Loop through the list of people who should take the poll. If they have 
# already taken the poll, print a message thanking them for responding. 
# If they have not yet taken the poll, print a message inviting them to take 
# the poll. 

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }

poll_takers = ["jen", "phil", "arthur", "adam", "jennefer", "hannah"]

for taker in poll_takers:
    print("Dear "+taker.title()+",")
    if taker in favorite_languages.keys():
        print("Thank you for participating in our poll.")
    else:
        print("Please take our poll.")
    print()