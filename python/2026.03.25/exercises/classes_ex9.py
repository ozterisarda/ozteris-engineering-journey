# Use the final version of electric_car.py from this section . 
# Add a method to the Battery class called upgrade_battery() . This method 
# should check the battery size and set the capacity to 85 if it isn’t already . 
# Make an electric car with a default battery size, call get_range() once, and 
# then call get_range() a second time after upgrading the battery . You should 
# see an increase in the car’s range .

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
        self.gas = "This is a electric car."
        self.Battery = self.Battery()
    def read_gas_meter(self):
        print("This is a electric car.")
    def fill_gas(self, value):
        print("This is a electric car.")
    class Battery():
        def __init__(self, battery = 50):
            self.battery = battery
            
        def describe_battery(self):
            print("Battery is "+str(self.battery)+".")
        def upgrade_battery(self):
            if self.battery < 80:
                self.battery = 80
                print("Battery upgraded.")
            else:
                print("Battery doesn't need to be upgrade.")
        def get_range(self):
            if self.battery < 50:
                rangel = "Low range"
            elif 80 > self.battery >= 50:
                rangel = "Medum range"
            else:
                rangel = "Long range"
            return rangel
my_car = ElectricCar("Telsa", "Model X", "2023")
my_car.Battery.upgrade_battery()
rangee = my_car.Battery.get_range()
print(rangee) 
        
    