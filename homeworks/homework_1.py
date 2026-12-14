"""Домашнее задание №2"""

class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education:
            education = "высшее образование есть"
        else:
            education = "высшего образования нет"

        print(f'меня зовут {self.name} я родился {self.birth_date} по професии {self.occupation}, {education}')


person1 = Person('Nicole','12.02.1988', 'doctor', True)
person2 = Person('Masha', '13.07.1999', 'police', False)
person3 = Person('Nick', '25.10.1997', 'engineering', True)

print(person1.name, person1.birth_date, person1.occupation, person1.higher_education)
print(person2.name, person2.birth_date, person2.occupation, person2.higher_education)
print(person3.name, person3.birth_date, person3.occupation, person3.higher_education)

person1.introduce()
person2.introduce()
person3.introduce()









