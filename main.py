# Object-Oriented Programming (OOP) – classes, objects, inheritance, methods

# TODO Practice by modeling real-world entities (e.g., Student, BankAccount).
'''
class Car():
    def __init__(self, company, model, year, color="Red"):
        self.company = company
        self.model = model
        self.year = year
        self.color = color

    def get_car_info(self):
        print(f"Company : {self.company}\nModel: {self.model}\nYear: {self.year}\nColor: {self.color}")


mustang = Car(company="Ford", model="Mustang", year=2020, color="Blue")

Car.get_car_info(mustang)

print("\n" *3)


class Student():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def school(self, schoolname):
        self.schoolname = "schoolname"

    def greet_student(self):
        print(f"Hi, {self.name}.\nWelcome to {self.schoolname} school.")

    def print_details(self):
        print(f"Student Name: {self.name}\nAge: {self.age}\nSchool: {self.schoolname}")


student_1 = Student(name="new_student", age=20)
student_1.school(schoolname="ABC")


# student_1.greet_student()
# print("\n")
# student_1.print_details()
# print(end="\n\n\n")


class Person():
    def __init__(self):
        self.name = "name"
        self.age = 20
        self.city = "city"


class BankAccount(Person):
    def __init__(self, balance):
        super().__init__()
        self.account_number = 86589
        self.bank_location = "Bank Location"
        self.name = "new name"
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"{amount} has been deposited to your account. The current available balance is {self.__balance}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} has been withdrawn from your account. The current available balance is {self.__balance}")
        else:
            raise Exception


    def get_account_info(self):
        print(f"Account Holder: {self.name}\nAccount Number: {self.account_number}\n"
              f"Available Balance: {self.__balance}\nAge: {self.age}\n"
              f"City: {self.city}\nBank Branch:{self.bank_location}")


person1 = BankAccount(1000)
person1.name = "Mike"
person1.age = 30
person1.bank_location = person1.city = "Tvl"
person1.account_number = 75858

person1.get_account_info()
'''

# TODO Bank account file backup
"""
import random


# ---------------------- Custom Exceptions ---------------------- #
class InsufficientInitialBalance(Exception):
    def __init__(self, message="Initial Balance should be more than 100."):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


class DepositAmountCannotBeNegative(Exception):
    print("Deposit amount cannot be less than zero.")


class CannotWithdrawMoreThanAvailableBalance(Exception):
    print("Please enter an amount less than your available balance of to withdraw")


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
                  f"Your available balance is {self.__balance}")

    def deposit(self, amount):
        if amount < 0:
            raise DepositAmountCannotBeNegative
        else:
            self.__balance += amount
            print(f"Deposit of {amount} successful. Your total balance is {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            raise CannotWithdrawMoreThanAvailableBalance(self.__balance)
        else:
            self.__balance -= amount

    def get_acc_info(self):
        print(f"Name:{self.name}\n"
              f"Age:{self.age}\n"
              f"Account Number: {self.__account_number}\n"
              f"Balance: {self.__balance}")
"""


class TestClass():
    def __init__(testing, name, age):
        testing.name = name
        testing.age = age

    def talk(testing):
        print(f"{testing.name} says Hello.")


p1 = TestClass(name="p1", age=12)
p1.talk()


class Dog:
    species = "Canis familiaris"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance method
    def description(self):
        return f"{self.name} is a {self.age} years old {self.species}"

    # Another instance method
    def speak(self, sound):
        return f"{self.name} says {sound}"


tommy = Dog(name="Tommy", age=3)
tommy.species = "Cat"
print(tommy.description())


print(tommy.speak("Meow"))
