# Modify the make_shirt() function so that shirts are large 
# by default with a message that reads I love Python . Make a large shirt and a 
# medium shirt with the default message, and a shirt of any size with a different 
# message .

def make_shirt(size="large", printed="I love Python."):
    """Print a size and written on it description for a shirt."""
    print("A "+size+" shirt with "+'"'+printed+'" written on it.')
make_shirt()
make_shirt(size="medium")
make_shirt(size="small",printed="and i love you.")