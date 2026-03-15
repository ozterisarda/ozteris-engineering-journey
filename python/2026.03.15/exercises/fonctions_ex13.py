# Write a function that accepts a list of items a person wants 
# on a sandwich . The function should have one parameter that collects as many 
# items as the function call provides, and it should print a summary of the sand
# wich that is being ordered . Call the function three times, using a different num
# ber of arguments each time .

def make_car(manufacturer, model, **info):
    car =  {}
    car["Manufacturer"]=manufacturer
    car["Model"]=model 
    for key, value in info.items():
        car[key] = value
    return car
new_car = make_car("Toyota", "Corolla", Genre="2013",Motorpower="500 Horse")
print(new_car)