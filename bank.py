class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Приватний атрибут

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{self.owner}: Поповнено на {amount}. Новий баланс: {self.__balance}")
        else:
            print("Сума поповнення має бути додатною.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{self.owner}: Знято {amount}. Залишок: {self.__balance}")
        else:
            print(f"{self.owner}: Недостатньо коштів або некоректна сума.")

    def get_balance(self):
        return self.__balance

# Тестування 3 акаунтів
acc1 = BankAccount("Олексій", 1000)
acc2 = BankAccount("Марія", 500)
acc3 = BankAccount("Іван", 0)

acc1.deposit(200)
acc2.withdraw(100)
acc3.withdraw(50)  # Спроба зняти більше, ніж є
print(f"Фінальний баланс {acc1.owner}: {acc1.get_balance()}")