import random


# ---------------------- Custom Exceptions ---------------------- #
class InsufficientInitialBalance(Exception):
    def __init__(self, message="Initial Balance should be more than 100."):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


class DepositAmountCannotBeNegative(Exception):
    def __init__(self, message="Deposit amount cannot be less than zero."):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


class CannotWithdrawMoreThanAvailableBalance(Exception):
    def __init__(self, message="Please enter an amount less than your available balance of to withdraw"):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


# ---------------------- Classes ---------------------- #
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def personal_info(self):
        print(f"Name: {self.name}\n"
              f"Age: {self.age}")


class BankAccount(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.__balance = 0
        self.__account_number = 0

    def create_account(self, initial_balance):
        if initial_balance < 100:
            raise InsufficientInitialBalance
        else:
            self.__balance = initial_balance
            self.__account_number = random.randint(1111111, 9999999)

            print(f"Your account has been successfully created."
                  f"Your account number is {self.__account_number}."
                  f"Your available balance is {self.__balance}.")

    def deposit(self, amount):
        if amount < 0:
            raise DepositAmountCannotBeNegative
        else:
            self.__balance += amount
            print(f"Deposit of {amount} successful. Your total balance is {self.__balance}.")

    def withdraw(self, amount):
        if amount > self.__balance:
            raise CannotWithdrawMoreThanAvailableBalance

        else:
            self.__balance -= amount
            print(f"Withdrawal of {amount} successful. Your total balance is {self.__balance}.")

    def balance_inquiry(self):
        print(f"Your available balance is {self.__balance}")

    def get_acc_info(self):
        print(f"Name:{self.name}\n"
              f"Age:{self.age}\n"
              f"Account Number: {self.__account_number}\n"
              f"Balance: {self.__balance}.")
