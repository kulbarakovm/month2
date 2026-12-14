""""Домашнее задание №5"""

class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @staticmethod
    def validate_phone_number(phone_number):
        if len(phone_number) == 10 and phone_number.isdigit():
            return True
        else:
            return False


class ContactList:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            contact = Contact(name, phone_number)
            cls.all_contacts.append(contact)
            print('Контакт успешно добавлен')
        else:
            raise ValueError('Неправильный номер телефона')


ContactList.add_contact('Карина', '0701111222')
ContactList.add_contact('Милана', '0555555777')
ContactList.add_contact('Айгерим', '0705555577')


for contact in ContactList.all_contacts:
    print('Имя:', contact.name)
    print('Телефон:', contact.phone_number)
    print('-------------------')