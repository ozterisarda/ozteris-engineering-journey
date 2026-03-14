# Start with your program from Exercise 8-7 . Write a while 
# loop that allows users to enter an album’s artist and title . Once you have that 
# information, call make_album() with the user’s input and print the dictionary 
# that’s created . Be sure to include a quit value in the while loop .

def make_album(artist_name, album_title, number_of_tracks=""):
    if number_of_tracks:
        album = {artist_name, album_title, number_of_tracks}
    else:
        album = {artist_name, album_title}
    return album
while True:
    user_artist_name = input("Artist name (Enter 'quit' for exit.): ")
    if user_artist_name == "quit":
        break
    user_album_title = input("Album title (Enter 'quit' for exit.): ")
    if user_album_title == "quit":
        break
    album = make_album(album_title=user_album_title,artist_name=user_artist_name)
    print(album)