""""Контрольная работа №1"""


class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # Геттеры
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # Сеттеры
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def make_sound(self):
        print('Животное издает звук')


class Dog(Animal):
    def make_sound(self):
        print('Собака говорит: Гав-гав!')


class Cat(Animal):
    def make_sound(self):
        print('Кошка говорит: Мяу-мяу!')


dog = Dog('Китдаймонд', 3)
kitty = Cat('Псих', 1)


dog.make_sound()
kitty.make_sound()


print('Имя собаки:', dog.get_name())
print('Возраст собаки:', dog.get_age())

print('Имя кошки:', kitty.get_name())
print('Возраст кошки:', kitty.get_age())


kitty.set_age(2)
kitty.set_name('Жирдяй')

dog.set_age(4)
dog.set_name('Килмонгер')


print('Новое имя кошки:', kitty.get_name())
print('Новый возраст кошки:', kitty.get_age())

print('Новое имя собаки:', dog.get_name())
print('Новый возраст собаки:', dog.get_age())


