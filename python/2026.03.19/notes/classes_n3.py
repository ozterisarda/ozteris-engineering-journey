# Child Class
'''
class Car():
    """A simple attempt to represent a car."""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0
    def get_descriptive_name(self):
        descriptive_name = self.make.title() +" "+ self.model.title() +" "+ str(self.year)
        return descriptive_name
    def read_odometer(self):
        print("Odometer: "+str(self.odometer))
    def update_odometer(self, new_value):
        if new_value >= self.odometer:
            self.odometer = new_value
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, value):
        if value > 0:
            self.odometer += value
        else:
            print("Invalid value!")
    
class ElectricCar(Car):
    def __init__(self,make, model, year):
        super().__init__(make,model,year)

my_car = ElectricCar("tesla", "model s", 2016)
print(my_car.get_descriptive_name())
: Tesla Model S 2016
'''
# Python'da classların kendisiyle aynı özelliklere sahip ancak farklı özellikleri de
# barındırabilen çocuklarını üretebiliriz. Bunu yapmak için önce child class'ımızın
# adına bir class oluşturuyoruz ve kalıtım aldığı class'ı parantezin içine yazıyoruz.
# Daha sonrasında ise normal class açarken de yaptığımız gibi __init__ fonksiyonuyla
# class'ımızın özelliklerini belirten bir fonksiyon oluşturacağız. Ancak o fonksiyonun
# içine geldiğimizde normalden farklı olarak özellikleri tanımlamak yerine 
# super().init(özellik1,özellik2...) yapısını kullanarak ebeveyinden özelliklerin
# tanımlamasını çekiyoruz. Artık önceki class'la kopya bir child class'ımız var.
'''
class Car():
    """A simple attempt to represent a car."""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0
    def get_descriptive_name(self):
        descriptive_name = self.make.title() +" "+ self.model.title() +" "+ str(self.year)
        return descriptive_name
    def read_odometer(self):
        print("Odometer: "+str(self.odometer))
    def update_odometer(self, new_value):
        if new_value >= self.odometer:
            self.odometer = new_value
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, value):
        if value > 0:
            self.odometer += value
        else:
            print("Invalid value!")
    
class ElectricCar(Car):
    def __init__(self,make, model, year):
        super().__init__(make,model,year)
        self.battery = 200
    def describe_battery(self):
        print("Battery is "+str(self.battery)".")

my_car = ElectricCar("tesla", "model x", 2020)
my_car.describe_battery()
: Battery is 200.
'''
# Child class'ımızı super'den farklı kılacak özellikler ekleyebiliriz. Bunu yapmak için 
# normalde class'ımıza özellik nasıl ekliyorsak aynı şekilde yapacağız. Super'den çektiğimiz
# özelliklerin üstüne yeni özellikleri ekliyoruz.
'''
class Car():
    """A simple attempt to represent a car."""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0
        self.gas = 200
    def get_descriptive_name(self):
        descriptive_name = self.make.title() +" "+ self.model.title() +" "+ str(self.year)
        return descriptive_name
    def read_odometer(self):
        print("Odometer: "+str(self.odometer))
    def update_odometer(self, new_value):
        if new_value >= self.odometer:
            self.odometer = new_value
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, value):
        if value > 0:
            self.odometer += value
        else:
            print("Invalid value!")
    def fill_gas(self, value):
        self.gas += value
    def read_gas_meter(self):
        print("Current gas is "+str(self.gas)+"L.")
    
class ElectricCar(Car):
    def __init__(self,make, model, year):
        super().__init__(make,model,year)
        self.battery = 200
        self.gas = "This is a electric car."
    def describe_battery(self):
        print("Battery is "+str(self.battery)+".")
    def read_gas_meter(self):
        print("This is a electric car.")
    def fill_gas(self, value):
        print("This is a electric car.")
my_car = ElectricCar("tesla", "model x", 2020)
my_car.fill_gas(200)
my_car_2 = Car("Mercedes", "s model", 2013)
my_car_2.fill_gas(100)
my_car_2.read_gas_meter()
: This is a electric car.
: Current gas is 300L.
'''
# Eğer child class'ımızda super'den kalan istemediğimiz, uyumsuz özellikleri silmek
# istiyorsak. O özelliğin üzerine başka bir işlev yazabiliriz. Böylece python
# eski işlevi okumayacak ve yeni tanımlanan işlevimizi okuyacaktır. Uyumsuz bir fonksiyon
# için bu yeni işlev işlevsiz bir işlev olmalıdır.

## Class in Class
'''
class Car():
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def describe_car(self):
        print("It's a "+str(self.year)+" "+self.make.title()+" "+self.model.title())
    class Gas():
        def __init__(self, gas=100):
            self.gas = gas
        def gas_value(self):
            print(str(self.gas)+"L gas remaining.")
my_car = Car("mercedes", "s class", 2013)
my_car.Gas().gas_value()
: 100L gas remaining.
'''
# Gerçek hayattaki olguları class'larla temsil ettikçe bir class'da
# çok fazla özellik olduğunu farkedeceksiniz. Bu özellikleri class
# içinde ayrı class olarak yazabilir ve böylece gruplandırabiliriz.
# Bunu yapmak için class'ımızın içinde yeni bir class oluşturacak ve 
# bu class'ı ana class'ımızda bir özellik olarak tanımlayacağız.
