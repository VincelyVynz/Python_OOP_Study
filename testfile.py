from bankaccount import *

mike = BankAccount(name="Mike", age= 20)
mike.create_account(initial_balance=100)

sam = BankAccount(name="Sam", age=30) ; print("\n"*3)

sam.create_account(initial_balance=2000) ; print("\n"*3)

mike.deposit(1000) ; print("\n"*3)

mike.withdraw(500)

print("\n"*3)

BankAccount.get_acc_info(mike)

print("\n"*3)
sam.balance_inquiry()


