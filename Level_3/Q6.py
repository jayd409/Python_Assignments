class Animal:
    def __init__(self, name):
        self.name = name
    def breathe(self):
        print(self.name, "is breathing")

class Dog(Animal):
    def bark(self):
        print(self.name, "says: Woof!")

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def move(self):
        print(self.brand, "is moving")

class Car(Vehicle):
    def honk(self):
        print(self.brand, "goes beep!")

class ElectricCar(Car):
    def charge(self):
        print(self.brand, "is charging")

class Father:
    def cooking(self):
        print("Father knows how to cook")

class Mother:
    def painting(self):
        print("Mother knows how to paint")

class Child(Father, Mother):
    def studying(self):
        print("Child is studying")

print("--- Single Inheritance ---")
my_dog = Dog("Rex")
my_dog.breathe()
my_dog.bark()

print("--- Multilevel Inheritance ---")
my_car = ElectricCar("Tesla")
my_car.move()
my_car.honk()
my_car.charge()

print("--- Multiple Inheritance ---")
my_child = Child()
my_child.cooking()
my_child.painting()
my_child.studying()