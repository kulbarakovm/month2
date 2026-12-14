""""Домашнее задание №3"""

TRIP_COST = 20

class TransportCard:
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            print('Ошибка! Сумма пополнения должна быть больше нуля.')
        else:
            self.__balance += amount
            print(f'Баланс пополнен на {amount} сом.')

    def pay_for_trip(self):
        if self.__balance >= TRIP_COST:
            self.__balance -= TRIP_COST
            print('Поездка оплачена!')
        else:
            print('Недостаточно денег на карте!')

card1 = TransportCard('Коля')
card2 = TransportCard('Тимоха')

card1.add_money(100)
card2.add_money(60)

print()

card1.pay_for_trip()
card1.pay_for_trip()
card1.pay_for_trip()

card2.pay_for_trip()
card2.pay_for_trip()

print()

card1.add_money(-50)
card2.add_money(0)

print()

print('Информация о картах:')

print('Владелец:', card1.get_owner())
print('Баланс:', card1.get_balance(), 'сом')

print()

print('Владелец:', card2.get_owner())
