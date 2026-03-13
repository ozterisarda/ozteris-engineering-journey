## Pozisyonel Argümanlar
'''
def describe_pet(animal_type, pet_name):
    print("I have a "+animal_type+".")
    print("My "+animal_type+"'s name is "+pet_name.title()+".")
describe_pet("hamster", "coco")
: I have a hamster.
: My hamster's name is Coco.
'''
# Bir fonksiyonu çağırdığınızda, içine yazdığınız her argümanı Python fonksiyonun kodundaki
# bir parametre ile eşleştirmek zorundadır. Bunu göstermenin en basit yolu fonkisoynu
# tanımlarken kullandığınız argüman sırasıyla çağırırken kullandığınız sıranın aynı olmasıdır. 
# önce hayvan cinsini, sonra ismini alacak şekilde tanımladıysanız önce cins sonra isim
# şeklinde çağırmalısınız.

## Anahtar-Değer Argümanları
'''
def describe_pet(animal_type, pet_name):
    print("I have a "+animal_type+".")
    print("My "+animal_type+"'s name is "+pet_name.title()+".")

describe_pet(pet_name="lenny",animal_type="dog")
describe_pet(animal_type="cat",pet_name="layla")
: I have a dog.
: My dog's name is Lenny.
: I have a cat.
: My cat's name is Layla.
'''
# Eğer pozisyonel argümanların sırasıyla uğraşmak istemiyorsanız anahtar-değer
# argümanlarını kullanabilirsiniz. Bir fonksiyonu çağırırken anahtar-değer argüman
# kullanmak sıradan bağımsız olarak istediğiniz parametreyi belirleyebilmenizi sağlar.
# Ayrıca yukarıdaki örnekte de görüldüğü üzere fonksiyonlar bir işi tekrar satırlarca
# kod yazmadan kolayca farklı durumlar için özelleştirilmiş şekilde yeniden yapabilmemizi
# sağlar.

## Varsayılan Değerler
'''
def describe_pet(pet_name, animal_type="pet"):
    print("I have a "+animal_type+".")
    print("My "+animal_type+"'s name is "+pet_name.title()+".")

describe_pet(pet_name="george")
describe_pet(pet_name="jumpy", animal_type="rabbit")
: I have a pet.
: My pet's name is George.
: I have a rabbit.
: My rabbit's name is Jumpy.
'''
# Bazen fonksiyon tanımlarken bir parametrenin zorunlu olarak çağrılırken belirlenmesini
# tercih etmeyebiliriz. Bir argümana fonksiyonu tanımlarken bir değer verirsek bu değer
# onun varsayılan değeri olur ve eğer fonksiyon çağrılırken o parametre boş bırakılırsa
# bu varsayılan değer devreye girer.

## Argüman Hatalarıyla Yüzleşmek
'''
def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")

describe_pet()
: Traceback (most recent call last): 
:   File "pets.py", line 6, in <module>
:     describe_pet()
: TypeError: describe_pet() missing 2 required positional arguments: 'animal_
: type' and 'pet_name'
'''
# Eğer fonksiyonu çağırırken eksik yada fazla argüman çağırırsanız Python bunu
# bir hata mesajıyla söyler. Bunlardan kaçınmak için argüman ismine, sayısına,
# sırasına dikkat etmelisiniz.

## Değer Döndürme
'''
names_and_lastnames = {
    "arda":"özteriş",
    "joel":"miller",
    "john":"marston",
    "polat":"alemdar",
    "ezel":"bayraktar",
    "ozzy":"osbourne"
}
def get_formatted_name(first_name, last_name):
    """Return full name, fully formatted."""
    formatted_name = first_name + " " + last_name

    return formatted_name.title()
for name, lastname in names_and_lastnames.items():
    full_name = get_formatted_name(first_name=name, last_name=lastname)
    print("Hello, "+full_name+"!")
: Hello, Arda Özteriş!
: Hello, Joel Miller!
: Hello, John Marston!
: Hello, Polat Alemdar!
: Hello, Ezel Bayraktar!
: Hello, Ozzy Osbourne!
'''
# Fonksiyonları bir şey yazdırmaktan yada direkt oalrak bişey yapmaktan ziyade
# arkaplanda işlemleri yapacak şekilde de ayarlayabiliriz. Misal yukarıdaki örnekte
# bir işlemi fonksiyon içinde verdiğimiz argüman için yaptırıyor ve return ile bir değer
# döndürüyoruz. Böylece çağırdığımız fonksiyon return ile döndürdüğümüz değeri taşıyacak
# ve fonksiyonu başka bir değişkene eşitlediğimizde o değer değişkenimize geçecek.
# Sonrasında ise değişkeni yazdırarak üzerinde işlem yapıp döndürdüğümüz değeri 
# kullanabiliriz.
'''
def get_formatted_name(first_name, last_name, middle_name=""):
    if middle_name:
        full_name = first_name + " " + middle_name + " " + last_name
    else:
        full_name = first_name + " " + last_name
    return full_name.title()

name = get_formatted_name(first_name="john", last_name="marston")
print(name)
name2 = get_formatted_name(first_name="marvin", middle_name="wait for it", last_name="eriksen")
print(name2)
: John Marston
: Marvin Wait For It Eriksen
'''
# Eğer isteğe bağlı argüman yapmak istersek opsiyonel olmasını istediğimiz argümanın
# varsayılan değerini boş bir string olarak tanımlayabilir ve sonrasında bir if-else
# yapısı kurarak eğer o argüman verildiyse farklı, verilmediyse farklı davranılmasını
# sağlayabiliriz. Böylece argüman çağrıldığında kullanılır ve çağrılmazsa hata almazsınız.
"""
def build_person(first_name, last_name, age=""):
    '''Make a person list with first_name and last_name'''
    first_name = first_name.title()
    last_name = last_name.title()
    if age:
        person = {
            "first_name":first_name,
            "last_name":last_name,
            "age":age,
        }
    else:
        person = {
            "first_name":first_name,
            "last_name":last_name,
        }
    return person
person1 = build_person(first_name="arda",last_name="özteriş")
person2 = build_person(first_name="tuğkan",last_name="gönültaş",age=37)
print(person1)
print(person2)
: {'first_name': 'Arda', 'last_name': 'Özteriş'}
: {'first_name': 'Tuğkan', 'last_name': 'Gönültaş', 'age': 37}
"""
# Fonksiyonlarla sadece string verisi değil liste, sözlük gibi daha karmaşık 
# veri yapıları da oluşturup döndürebilirsiniz. Böylece sadece yazısal dönüt değil
# üzerinde çalışmanıza imkan veren veri setleri döndürmüş oluruz.
"""
def get_formatted_name(first_name, last_name):
    '''Return a full name, neatly formatted.'''
    full_name = first_name + ' ' + last_name
    return full_name.title()

while True:
    print("What is your name?")
    f_name = input("First name (Enter 'quit' for exit.): ")
    if f_name == "quit":
        break
    l_name = input("Last name (Enter 'quit' for exit.):  ")
    if l_name == "quit":
        break
    name = get_formatted_name(first_name=f_name,last_name=l_name)
    print("Hello, "+name+"!\n")
: What is your name?
: First name (Enter 'quit' for exit.): arda
: Last name (Enter 'quit' for exit.):  özteriş
: Hello, Arda Özteriş!
: 
: What is your name?
: First name (Enter 'quit' for exit.): quit
"""
# Fonksiyonları while ve inputla birlikte kullanarak kullanıcı tabanlı geri dönüt
# mekanizmasını çok daha verimli hale getirebiliriz. 