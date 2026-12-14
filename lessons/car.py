"""ООП - объекто-ориентированная програмирование"""

class MyCar:
    # методы:
    # initialize - конструктор, инициализатор
    def __init__(self, color , marka):
        # свойства объекта
        self.marka = marka
        self.color = color
        print(f'в конструкторе: {self}')

    def drive_to(self, distination):
        # self.model = "x5"
        print(f"Машина марки {self.marka} едет в сторону {distination}")

    def change_color(self, new_color):
        self.color = new_color

if __name__ == '__main__':

    car1 = MyCar("black", "BMW")
    car2 = MyCar("white", "Audi")
    print(f'Car1: {car1.color}, {car1.marka}')
    print(f'Car2: {car2.color}, {car2.marka}')
    car2.drive_to("Токмок")
# создать класс для персонажа игры и 1-2 объекта


# class Hero:
#     def __init__(self, height, weight, color, nationality, strenght, ability):
#         self.height = height
#         self.weight = weight
#         self.color = color
#         self.nationality = nationality
#         self.strenght = strenght
#         self.ability = ability
#
# hero1 = Hero("230", "189", "green", "ork", "67", "55")
# hero2 = Hero("185", "95", "black", "aliance", "47", "34")
#
# def attack(self, energy):
#     if energy > self.ability:
#         print(f'{hero1} атакует {hero2} и потратил ({energy} - {hero1.ability})')
#     else:
#         print('удар не был нанесен')









