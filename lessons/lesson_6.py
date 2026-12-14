class Flying:
    def fly(self):
        print('умею летать')

class Swimming:
    def swim(self):
        print('умею плавать')

class Duck(Flying, Swimming):
    pass

# миксин (это класс, от него объекты не создаются, чтоб в нем содержались методы других классов)
class InfoMixin:
    def show_info(self):
        print(self.get_info())

class ObjectWithName:
    def __init__(self, name):
        self.name = name

class Product(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Товар: {self.name}"

class Room(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Помещение: {self.name}"

Product('кроссовки').show_info()
Room('аудитория 4/3').show_info()


donald = Duck()
donald.fly()
donald.swim()



