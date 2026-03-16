### Sınıflar
## Sınıflara Giriş
'''
class Dog():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sit(self):
        print(self.name.title()+" is now sitting.")
    def roll(self):
        print(self.name.title()+" is rolled over.")
'''
# Bir sınıf oluşturmak için class Sınıf_adı(): yapısını kullanırız. Daha sonrasında ise
# "def __init__(self, özellik1, özellik2...):
#    self.özellik1 = özellik1
#    self.özellik2 = özellik2" yapısı ile class'ımıza kişilik onu tanımlayan temel
# özellikleri ekliyoruz. Self özelliği her zaman eklenmelidir çünkü o class'ın her üyesinin
# benliğini ifade eder ve objemizin herhangi bir özelliğine self metoduyla erişim sağlarız.
# __init__ ise kişisel özellikleri almakta kullanılan standart bir python metodudur.
# Tüm bunlardan sonra ise farklı kodlara sahip yeni özellikler eklemek için 
# "def özel_özellik(self):" yapısını kullanabiliriz.
'''
class Dog():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sit(self):
        print(self.name.title()+" is now sitting.")
    def roll(self):
        print(self.name.title()+" is rolled over.")
dog_1 = Dog("George", 13)
print("My dog's name is "+dog_1.name.title()+".")
print("He is "+str(dog_1.age)+" years old.") 
: My dog's name is George.
: He is 13 years old.
'''
# Bir class oluşturduktan sonra o class'tan bir obje oluşturmak için
# "obje_adi = class_adi(özellik_1, özellik_2)" yapısını kullanabiliriz. Daha sonrasında ise
# bu oluşturduğumuz objenin özelliklerine erişmek için "obje_adi.özellik_1" yapısını
# kullanıyoruz bu yapı objenin içinde __init__ modülünü çalıştırır ve self ile sağlanan
# kişilik özelliklerine erişim sağlar.
'''
class Dog():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sit(self):
        print(self.name.title()+" is now sitting.")
    def roll(self):
        print(self.name.title()+" is rolled over.")
dog_1 = Dog("George", 13)
dog_1.sit()
dog_1.roll()
: George is now sitting.
: George is rolled over.
'''
# Eğer class'ımızdan oluşturuğumuz objenin class'ta tanımladığımız bir fonksiyonu
# yerine getirmesini istiyorsak "obje_1.fonksiyon()" yapısını kullanabiliriz. Bu
# yapı Pythona obje_1'in sahip olduğu class'a gidip fonksiyon() fonksiyonunu bulup
# çalıştırmasını söyler.
'''
class Dog():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sit(self):
        print(self.name.title()+" is now sitting.")
    def roll(self):
        print(self.name.title()+" is rolled over.")
dog_1 = Dog("George", 13)
dog_2 = Dog("Lucy", 8)
dog_1.sit()
dog_2.roll()
: George is now sitting.
: Lucy is rolled over.
'''
# Bir class'tan birden fazla obje oluşturabilir, bunlara ayrı ayrı özellikler 
# tanımlayabilir ve istediğimiz zaman, istediğimiz objenin, istediğimiz özelliğine 
# erişebiliriz. Köpeklerin tanımladığımız özellikleri aynı olsa bile Python ikisini
# birbirinden ayrı oluşturur çünkü Python'un ikisini ayırabildiği id'leri vardır.
'''
class Car():
    """A simple attemt to represent a car"""
    def __init__(self, maker, model, year):
        self.maker = maker
        self.model = model
        self.year = year
    def ger_descriptive_name(self):
        full_name = self.maker.title()+" "+self.model.title()+" "+str(self.year)
        return full_name
car_1 = Car("toyota", "corolla", 2013)
print(car_1.ger_descriptive_name())
: Toyota Corolla 2013
'''
# Yukarıdaki gibi bir class fonksiyonunu return ile değer döndürecek şekilde
# ayarlayabilir ve çağırabiliriz.
