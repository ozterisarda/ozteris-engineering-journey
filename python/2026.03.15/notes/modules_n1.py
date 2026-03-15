### Modüller
## Modül Oluşturma

def make_pizza(size,shape,*toppings):
    print("Making "+size+" sized "+shape+" pizza with following toppings: ")
    for topping in toppings:
        print("- "+topping.title())