"""Домашнее задание №2"""
from tokenize import group


class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        print(f'Привет! Меня зовут {self.name}, Я родился {self.birth_date} '
              f'работаю {self.occupation}, высшее образование {self.higher_education}')

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        print(f'Привет! Меня зовут {self.name}, Я одноклассник,'
              f'учусь в группе {self.group_name}, родился {self.birth_date},'
              f'работаю {self.occupation}')

class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        print(f'Привет! Меня зовут {self.name}, Я друг,'
              f'родился {self.birth_date}, работаю {self.occupation} '
              f'моё хобби {self.hobby}')

classmate1 = Classmate('Дима','12.02.1998', 'сантехник', True, 'шахматами')
classmate2 = Classmate('Николай', '16.08.1992', 'дизайнер', False, 'рисованию')

friend1 = Friend('Марат', '25.06.1996', 'юристом', False, 'дота')
friend2 = Friend('Кутубек', '15.02.2002', 'электриком', True, 'cs2')

classmate1.introduce()
classmate2.introduce()

friend1.introduce()
friend2.introduce()


# Дополнительное задание №2
class BestFriend(Friend):
    def __init__(self, name, birth_date, occupation, higher_education, hobby, shared_memory):
        super().__init__(name, birth_date, occupation, higher_education, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()
        print(f'Наше общее воспоминание: {self.shared_memory}')

best_friend = BestFriend(
    'Эркин',
    '08.12.2005',
    'инженером',
    True,
    'балду гонять',
    'Вместе ездили в Ала-Арчу'
)

print('\nИнформация о лучшем друге:')
best_friend.introduce()
