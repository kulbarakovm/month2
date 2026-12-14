from lessons.car import MyCar

# Наследование
#родительский класс, суперкласс
# дочерние классы, потомки, подклассы
class ElectricCar(MyCar):
    def __init__(self, marka, color, battery = 0):
        super().__init__(marka, color)
        self.battery = battery

    # переопределение
    def drive_to(self, destination):
        if self.battery < 10:
            self.battery -= 10
            print(f'Электро-машина марки {self.marka} едет в сторону {destination}')
        else:
            print(f'Мало заряда, не могу поехать в {destination}')

    # новый метод
    def charge_battery(self):
        print("Идет заряд...")
        self.battery = 100


class SportCar(MyCar):
    pass

tesla = ElectricCar('Tesla','yellow')
print(tesla.marka, tesla.color, tesla.battery)
tesla.drive_to('Bishkek')
tesla.charge_battery()
tesla.drive_to('Bishkek')

# полиморфизм
car1 = MyCar('mercedes', 'black')
ferrari = SportCar('Ferrari', 'dark blue')

tesla.drive_to(destination='Каракол')
car1.drive_to(destination='Каракол')
ferrari.drive_to(destination='Каракол')


vehicles = [car1, ferrari, tesla]
for v in vehicles:
    v.drive_to('Каракол')

