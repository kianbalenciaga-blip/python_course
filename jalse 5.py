class Vehicle:
    def init(self, vtype, brand, year):
        self.vtype = vtype
        self.brand = brand
        self.year = year


class Car(Vehicle):
    def init(self, brand, year, doors):
        Vehicle.init(self, "car", brand, year)
        self.doors = doors

    def print_result(self):
        print(self.vtype, self.brand, self.doors, "dar", self.year)


class Motorcycle(Vehicle):
    def init(self, brand, year, wheels):
        Vehicle.init(self, "motor", brand, year)
        self.wheels = wheels

    def print_result(self):
        print(self.vtype, self.brand, self.wheels, "charkh", self.year)


print("1. car")
print("2. motor")

choice = input("noe vasile ra entekhab konid: ")

if choice == "1":
    brand = input("brand: ")
    doors = int(input("tedad dar: "))
    year = int(input("year: "))

    v = Car(brand, year, doors)

elif choice == "2":
    brand = input("brand: ")
    year = int(input("year: "))

    while True:
        wheels = int(input("tedad charkh (2 ya 4): "))
        if wheels == 2 or wheels == 4:
            break
        else:
            print("faghat 2 ya 4 mojaz ast")

    v = Motorcycle(brand, year, wheels)

else:
    print("entekhab eshtebah")
    v = None


if v is not None:
    print("\nnatije nahayi:")
    v.print_result()