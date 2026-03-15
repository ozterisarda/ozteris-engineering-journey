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
print_design(designss[:])
show(printed_designs)
print(designss)
: Pineappleis printing.
: Bananais printing.
: Appleis printing.
: 
: Printed designs: 
: Pineapple
: Banana
: Apple
: ['apple', 'banana', 'pineapple']
'''
# Eğer listeyi değiştirecek fonksiyonun listemizi değiştirmeden işlemi yapmasını istiyorsak
# fonksiyona parametre olarak orjinal listeyi değil de listenin sonuna [:] ekleyerek
# listenin bir kopyasını verebiliriz. Böylece işlem yine gerçekleşir ancak orjinal listemiz
# değişmez.

## Rastgele Sayıda Argüman Alma
'''
def make_pizza(*toppings):
    print("Making pizza with following toppings: ")
    for topping in toppings:
        print("- "+topping.title())
make_pizza("cheese", "tomato sauce", "peppers", "onions")
: Making pizza with following toppings: 
: - Cheese
: - Tomato Sauce
: - Peppers
: - Onions
'''
# Bazen kaç tane argüman alacağınız belli olmaz böyle durumlarda fonksiyonu tanımlarken
# koyduğunuz argümanın yanına * koyarak Pythonun o argümanın adına bir demet oluşturmasını
# ve gelen tüm argümanları bu demete yerleştirmesini söyler. Böylece kaç tane argüman
# geleceğini önceden bilmenize gerek kalmadan istediğiniz kadar argüman alabilirsiniz.
'''
def make_pizza(size,shape,*toppings):
    print("Making "+size+" sized "+shape+" pizza with following toppings: ")
    for topping in toppings:
        print("- "+topping.title())
make_pizza("medium","square","cheese", "tomato sauce", "peppers", "onions")
: Making medium sized square pizza with following toppings: 
: - Cheese
: - Tomato Sauce
: - Peppers
: - Onions
'''
# Eğer bildiğiniz sayıda ve bilmediğiniz sayıda argüman isteme işini birlikte yapmak
# istiyorsanız belirli argümanları önce yazıp daha sonra yine aynı şekilde belirsiz
# argümanınızı * ile yapabilirsiniz. Daha sonra ise çağırırken belirli argümanları
# sıraya göre en son da istediğiniz kadar belirsiz argüman çağırabilirsiniz.

## Anahtar-Değer Argümanları Almak
'''
def build_profile(first, last, **info):
    profile = {}
    profile["First Name"] = first.title()
    profile["Last Name"] = last.title()
    for k, v in info.items():
        if type(v) != str:
            profile[k.upper()] = v
        else:
            profile[k.title()] = v.title()
    return profile
user_profile = build_profile(
    "arda",
    "özteriş",
    country="turkey",
    field="computer engineering",
    gpa =2.72,
)
def show_profile(profile):
    for key, value in profile.items():
        print(key +": "+ str(value))
show_profile(user_profile)
: First Name: Arda
: Last Name: Özteriş
: Country: Turkey
: Field: Computer Engineering
: GPA: 2.72
'''
# Eğer kullanıcıdan belirli argümanları ve farazi sayıda key, value çiftleri alıp bunlardan
# bir liste yapmak istiyorsanız fonksiyonu tanımlarken belirli argümanları sırayla yazmalı
# ve key value çiftleri almak için bir argümanın yanında ** kullanmalısınız. Bu ** pythona
# farazi sayıda gelen key, value çiftlerini almasını bir sözlüük içinde saklamasını söyler. 

### Modüller
## Modül Entegre Etme
'''
import modules_n1
modules_n1.make_pizza("small", "circle", "tomato sauce", "cheese")
: Making small sized circle pizza with following toppings: 
: - Tomato Sauce
: - Cheese
'''
# Oluşturulmuş bir modülü kodumuza entegre etmek için önce "import modülismi" yapısını
# kullanarak istediğimiz modülü entegre eder ve sonrasında modülü ve içindeki fonksiyonu
# kullanmak için "modülismi.fonksiyonismi()" yapısını kullanırız. Böylece başka dosyalarda
# yarattığımız fonksiyonları hiç kalabalık yapmadan diğer projelerimizde kullanabiliriz.
'''
from modules_n1 import make_pizza
make_pizza("small", "circle", "tomato sauce", "cheese")
: Making small sized circle pizza with following toppings: 
: - Tomato Sauce
: - Cheese
'''
# Bazen bir modüldeki sadece birkaç belirli fonksiyona ihtiyaç duyabilirsiniz bunu yapmak
# için "from modül_adı import fonksiyon_adı1, fonksiyon_adı2,..." yapısını kullanabilirsiniz.
# Ayrıca böyle yaptığınızda fonksiyonu çağırırken modülün adını belirmenize gerek kalmaz.
# Normal fonksiyon çağırır gibi çağırabilirsiniz.
'''
from modules_n1 import make_pizza as mp 
mp("small", "circle", "tomato sauce", "cheese")
: Making small sized circle pizza with following toppings: 
: - Tomato Sauce
: - Cheese
'''
# Bir modüldeki spesifik bir fonksiyonu çağırdıktan sonra ona bir takma ad vererek bu 
# import ettiğiniz dosya içerisinde o adla çağrılmasını sağlayabilirsiniz. Bunu yapmak
# için "from modül_ismi import fonksiyon_ismi as takma_ad" yapısını kullanabilirsiniz. 
'''
import modules_n1 as mn1 
mn1.make_pizza("small", "circle", "tomato sauce", "cheese")
: Making small sized circle pizza with following toppings: 
: - Tomato Sauce
: - Cheese
'''
# Fonksiyona yapabildiğimiz gibi bir modüle de takma ad verebiliriz bunu yapmak için
# fonksiyona benzer şekilde "import modul_ismi as takma_isim" yapısını kullanabiliriz.
'''
from modules_n1 import *
make_pizza("small", "circle", "tomato sauce", "cheese")
: Making small sized circle pizza with following toppings: 
: - Tomato Sauce
: - Cheese
'''
# Eğer bir modüldeki tüm fonksiyonları kendi isimleriyle import etmek istiyorsanız
# "from modül_ismi import *" yapısını kullanabilirsiniz. Böylece o modüldeki tüm fonksiyonlar
# bu dosyaya gizlice kopyalanır ve modül isminden bağımsız olarak fonksiyonları
# çağırabilirsiniz. Büyük modülleri tamamen kopyalamak önerilmez çünkü eğer o modülde
# sizin mevcut programınızla aynı adda bir fonksiyon varsa böyle yaptığınızda python
# sizin var olan fonksiyonunuzun üstüne çağırdığınız fonksiyonu yazar. 

