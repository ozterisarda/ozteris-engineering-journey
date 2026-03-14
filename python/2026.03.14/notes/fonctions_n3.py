'''
def greet_users(names):
    for a in names:
        print("Hello, "+a.title()+"!")
usernames = ["arda", "john", "ellie"]
greet_users(usernames)
: Hello, Arda!
: Hello, John!
: Hello, Ellie!
'''
# Fonksiyonları, liste gibi verileri ve loopları birlikte kullanarak verimli şekilde
# veri işleyebiliriz. Üstteki gibi bir listeyi bir fonksiyona argüman olarak verebilir
# ve sonrasında o argümanı bir döngüyle işleyebiliriz. Böylece döngünün kodunu değiştirmekle
# uğraşmadan istediğimiz kadar ve farklı listelerle fonksiyonu çağırarak verim üretiyoruz. 
'''
designss = ["apple", "banana", "pineapple"]
printed_designs = []
def print_design(unprinted_designs):
    while unprinted_designs:
        printing_design = unprinted_designs.pop()
        print(printing_design.title()+"is printing.")
        printed_designs.append(printing_design)
def show(printed_designs):
    print()
    print("Printed designs: ")
    for printed_design in printed_designs:
        print(printed_design.title())
print_design(designss)
show(printed_designs)
: Pineappleis printing.
: Bananais printing.
: Appleis printing.
: 
: Printed designs:
: Pineapple
: Banana
: Apple
'''