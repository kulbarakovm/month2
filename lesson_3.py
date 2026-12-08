# Инкапсуляция - сокрытие

class BankAccount:
    def __init__(self, name, balance, secret_code):
        self._name = name
        self.__balance = balance
        self.__secret_code = None
        self.__secret_code(secret_code)

    # геттер для баланса
    def get_balance(self):
        return self.__balance

    # геттер секретного кода
    def get_secret_code(self):
        return self.__secret_code

    # сеттер
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            # print('слишком короткий код, введите больше чисел и букв')
            raise ValueError ('слишком короткий код, введите больше чисел и букв')
        self.__secret_code = new_secret_code

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, new_balance):
        self.__balance = new_balance

asanbek_account = BankAccount('asanbek_account','20000', '12345')
print(asanbek_account._name)
asanbek_account.__balance = -1000
# name mangling - искажение имени
asanbek_account._name = 'Damir'
print(asanbek_account.__dict__)
print(asanbek_account._name, asanbek_account.__balance)
print(asanbek_account.get_balance())
print(asanbek_account.get_secret_code())
print(asanbek_account.balance)