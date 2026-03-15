# Start with your work from Exercise 8-10 . Call the 
# function make_great() with a copy of the list of magicians’ names . Because the 
# original list will be unchanged, return the new list and store it in a separate list . 
# Call show_magicians() with each list to show that you have one list of the origi
# nal names and one list with the Great added to each magician’s name .

magicians = ["merlin", "gandalf", "dumbledor"]
greats = []
def show_magicians(magicians_list):
    magicians_list.sort()
    if magicians_list == magicians:
        print("Magicians: ")
        for magician in magicians_list:
            print(magician)
    else:
        print("Greats: ")
        for magician in magicians_list:
            print(magician)
def make_great(magicians_list):
    while magicians_list:
        current_magician = magicians_list.pop().title()+" the Great"
        greats.append(current_magician)
        

        
make_great(magicians[:])
show_magicians(greats)
print()
show_magicians(magicians)