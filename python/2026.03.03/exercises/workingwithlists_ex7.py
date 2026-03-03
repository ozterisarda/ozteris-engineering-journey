# Make a list of the first 10 square (that 
# is, the square of each integer from 1 through 10), and use a for loop to print out 
# the value of each square.

squares = [square ** 2 for square in range(1,11)]

for a in squares:
    print(a)