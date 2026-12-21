class BankAccount:
    def __init__ (self, account_num, balance):
        self.account_num = account_num
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Депозит: {amount}. balance {self.__balance}")

    def get_bal(self):
        return self.__balance
account = BankAccount("98765", 1000)
account.deposit(500)
print(account.get_bal())
