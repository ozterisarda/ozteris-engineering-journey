''' 
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def describe(self):
        describe_car = "It's a "+str(self.year)+" "+self.make.title()+" "+self.model.title()+"."
        return describe_car
    def read_odometer(self):
        print("This car has "+str(self.odometer)+" miles on it.")
car_1 = Car("toyota", "corolla", 2013)
print(car_1.describe())
car_1.read_odometer()
: It's a 2013 Toyota Corolla.
: This car has 0 miles on it.
'''
# Yukarıda görüldüğü gibi class'larımızda belirli değerlere sahip ve atanmayan özellikler
# bulundurabiliriz. Bu tip özellikleri __init__ fonksiyonuna yazmayız çünkü değer olarak
# girilmesini istemiyoruz, zaten belirli bir varsayılan değeri var.
'''
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def describe(self):
        describe_car = "It's a "+str(self.year)+" "+self.make.title()+" "+self.model.title()+"."
        return describe_car
    def read_odometer(self):
        print("This car has "+str(self.odometer)+" miles on it.")
car_1 = Car("toyota", "corolla", 2013)
print(car_1.describe())
car_1.odometer = 2500
car_1.read_odometer()
: It's a 2013 Toyota Corolla.
: This car has 2500 miles on it.
'''
# Bir özelliğin değerini değiştirmenin bir yolu o değeri obje üzerind değiştirmektir.
# Böylece o objenin belirli bir özelliğine direkt erişir ve bir değer atarız.
'''
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def describe(self):
        describe_car = "It's a "+str(self.year)+" "+self.make.title()+" "+self.model.title()+"."
        return describe_car
    def update_odometer(self, mileage):
        self.odometer = mileage
    def read_odometer(self):
        print("This car has "+str(self.odometer)+" miles on it.")
car_1 = Car("toyota", "corolla", 2013)
print(car_1.describe())
car_1.update_odometer(25)
car_1.read_odometer()
: It's a 2013 Toyota Corolla.
: This car has 25 miles on it.
'''
# Bir objenin bir özelliğini değiştirmenin bir diğer yolu da class'ı tanımlarken bir
# özelliğin değerini değiştirebilecek bir fonksiyon tanımlamaktır. Yukarıdaki gibi
# self ve girilecek bir değiştirme değeri alan bir fonksiyon tanımlarız ve
# self.degistirilecek_deger ile değere erişip o değeri girilen değerle değiştiririz.
'''
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def describe(self):
        describe_car = "It's a "+str(self.year)+" "+self.make.title()+" "+self.model.title()+"."
        return describe_car
    def update_odometer(self, mileage):
        if mileage >= self.odometer:
            self.odometer = mileage
        else:
            print("You can't roll back an odometer!")
    def read_odometer(self):
        print("This car has "+str(self.odometer)+" miles on it.")
car_1 = Car("toyota", "corolla", 2013)
print(car_1.describe())
car_1.update_odometer(25)
car_1.read_odometer()
car_1.update_odometer(23)
car_1.read_odometer()
: It's a 2013 Toyota Corolla.
: This car has 25 miles on it.
: You can't roll back an odometer!
: This car has 25 miles on it.
'''
# Yukarıdaki gibi özelliği değiştiren modüle şartlar ve yeni durumlar da ekleyerek güncellemeyi
# daha gerçeğe uygun hale getirebilirsiniz.
