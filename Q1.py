#Q 1
class BankAccount:
    __balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient Balance!")
        else:
            self.__balance -= amount
            print("Withdrawn:", amount)
            print("Remaining Balance:", self.__balance)

    def get_balance(self):
        print("Current Balance:", self.__balance)


# Object 1
acc1 = BankAccount()

print("---- Account 1 ----")
acc1.deposit(5000)
acc1.withdraw(3000)
acc1.get_balance()


# Object 2
acc2 = BankAccount()

print("---- Account 2 ----")
acc2.deposit(2000)
acc2.withdraw(15000)
acc2.get_balance()

