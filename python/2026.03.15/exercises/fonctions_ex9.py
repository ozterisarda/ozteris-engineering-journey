# Make a list of magician’s names . Pass the list to a function 
# called show_magicians(), which prints the name of each magician in the list .

magicians = ["merlin", "gandalf", "dumbledor"]
def show_magicians(magicians_list):
    print("Magicians: ")
    for magician in magicians_list:
        print(magician.title())
show_magicians(magicians)