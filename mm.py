
# class Phone:
#     def __init__(self, model):
#         self.model = model
#         self.is_on = False

#     def turn_on(self):
#         self.is_on = True
#         print(f"{self.model} телефону күйгүзүлдү.")

#     def turn_off(self):
#         self.is_on = False
#         print(f"{self.model} телефону өчүрүлдү.")

#     def show_status(self):
#         if self.is_on:
#             print(f"{self.model}: телефондун абалын кору.")

# phone = Phone("Samsung")
# phone.turn_on()
# phone.show_status()
# phone.turn_off()
# phone.show_status()



# class ParkingLot:
#     def __init__(self, spots, fee, cars=0):
#         self.spots = spots
#         self.fee = fee
#         self.cars = cars

#     def park_cars(self, incoming_cars, hours):
#         if incoming_cars <= 0 or hours <= 0:
#             print("Унаа саны же саат туура эмес!")
#             return

#         for _ in range(1, incoming_cars + 1):
#             if self.spots > 0 and hours >= 1:
#                 self.spots -= 1
#                 self.cars += 1
#                 cost = hours * self.fee
#                 print(f"Унаа #{self.cars} кирди. Төлөм: {cost} сом. ")
#                 print(f"Калган бош орун: {self.spots}")
                
#             else:
#                 print("Бош орун калган жок!")
#                 break

# lot = ParkingLot(spots=3, fee=50, cars=0)
# lot.park_cars(incoming_cars=5, hours=2)



# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def show_balance(self):
#         print('Баланс:', self.__balance)

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

# account = BankAccount(2000)
# account.deposit(500)
# account.show_balance()



# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def show_balance(self):
#         print(self.__balance)

# account = BankAccount(2000)
# account.show_balance()



# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_info(self):
#         print(f"Name: {self.name}, Age: {self.age}")

# user = User('Aidar', 16)
# user.show_info()



# class Student:
#     def __init__(self, age):
#         self._age = age

#     @property
#     def age(self):
#         return self._age

#     @age.setter
#     def age(self, value):
#         if value >= 0:
#             self._age = value
#         else:
#             print("Жаш терс болбошу керек!")


# student = Student(16)
# print(student.age)

# student.age = 17
# print(student.age)



# class Account:
#     def __init__(self, balance):
#         self._balance = 0
#         self.balance = balance 

#     @property
#     def balance(self):
#         return self._balance 

#     @balance.setter
#     def balance(self, value):
#         if value >= 0: 
#             self._balance = value
#         else:
#             print("Маани туура эмес! Баланс 0дөн кичине болбошу керек.")


# acc = Account(1000)
# print(acc.balance)  

acc.balance = -200  
print(acc.balance)  

acc.balance = 1500
print(acc.balance)  





a = int(ввод("asdfghj"))