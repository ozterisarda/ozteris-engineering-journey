# Make a dictionary called favorite_games. Think of three 
# names to use as keys in the dictionary, and store one to three favorite games 
# for each person. To make this exercise a bit more interesting, ask some friends 
# to name a few of their favorite games. Loop through the dictionary, and print 
# each person’s name and their favorite games. 

favorite_games = {
    "arda":["red dead redemption 2","the last of us","elden ring",],
    "enes":["expedition 33","uncharted 4","god of war",],
    "alperen":["the last of us", "undertale", "limbo",],
}

for name, games in favorite_games.items():
    print(name.title()+"'s favorite games are: ")
    for game in games:
        print(game.title())
    print()