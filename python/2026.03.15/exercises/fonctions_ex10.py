# Start with a copy of your program from Exercise 8-9 . 
# Write a function called make_great() that modifies the list of magicians by add
# ing the phrase the Great to each magician’s name . Call show_magicians() to 
# see that the list has actually been modified . 

magicians = ["merlin", "gandalf", "dumbledor"]
def show_magicians(magicians_list):
    print("Magicians: ")
    for magician in magicians_list:
        print(magician)
def make_great(magicians_list):
    for magician_number in range(len(magicians_list)):
        magicians[magician_number] = magicians[magician_number].title()+" the Great"
make_great(magicians)
show_magicians(magicians)
