# Make several dictionaries, where the name of each dictionary is the 
# name of a pet. In each dictionary, include the kind of animal and the owner’s 
# name. Store these dictionaries in a list called pets. Next, loop through your list 
# and as you do print everything you know about each pet.

maya = {
    "race":"chiwawa",
    "owner":"aysel"
}
attila = {
    "race":"husky",
    "owner":"arda",
}
pets = [maya,attila]

for pet in pets:
    print("Race: "+pet["race"].title())
    print("Owner: "+pet["owner"].title())
    print()