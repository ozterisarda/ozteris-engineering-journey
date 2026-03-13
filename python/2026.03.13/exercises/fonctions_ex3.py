# Write a function called make_shirt() that accepts a size and the 
# text of a message that should be printed on the shirt . The function should print 
# a sentence summarizing the size of the shirt and the message printed on it .
# all the function once using positional arguments to make a shirt . Call the 
# function a second time using keyword arguments . 

def make_shirt(size, printed):
    """Print a size and written on it description for a shirt."""
    print("A "+size+" shirt with "+'"'+printed+'" written on it.')
make_shirt("large","Great power comes great responsibility.")
make_shirt(size="small",printed="I am Iron Man.")
