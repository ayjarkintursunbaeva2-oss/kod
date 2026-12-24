

# for i in range(3):
#     name = input("Окуучунун атын жаз: ")
#     with open("students.txt", "a") as f:
#         f.write(name + "\n")

# print("\nФайлдагы аттар:")
# with open("students.txt", "r") as f:
#     for line in f:
#         print(line.strip())



# open("expenses.txt", "w").close()
# for i in range(3):
#     name = input("Досуңдун атын жаз: ")
#     phone = input("Телефон номерин жаз: ")
#     with open("friends.txt", "a") as f:
#         f.write(name + " - " + phone + "\n")

# print("\nДостордун тизмеси:")
# with open("friends.txt", "r") as f:
#     for line in f:
#         print(line.strip())





# open("expenses.txt", "w").close()

# for i in range(3):
#     name = input("Чыгымдын аты: ")
#     amount = input("Суммасы: ")
#     with open("expenses.txt", "a") as f:
#         f.write(f"{name} - {amount}\n")

# print("\nКүнүмдүк чыгымдар:")
# with open("expenses.txt", "r") as f:
#     for line in f:
#         print(line.strip())




# try:
#   f = open("test.txt", "r")
#   print(f.read())
# except FileNotFoundError:
#   print("Файл табылган жок.")
# else:
#   print("Файл ийгиликтүү окулду.")
# finally:
#   print("Текшерүү аяктады.")





# try:
#     number1 = int(input("Сан киргизиниз:"))
#     number2 = int(input("Сан киргизиниз:"))
#     print(number1 / number2)
# except ValueError:
#         print("Сан киргизиниз")



# try:
#     year = int(input("Тулган жылынды жаз:"))
#     if year > 2026 or year < 0:
#         print("тура эмес жыл")
#     else:
#         age = 2026 - year
#         print("жашын:", age)
# except ValueError:
#     print("сан жаз")



# fruits = ["Алма", "Банан", "Киви", "Ананас", "Алмурут"]

# try:
#     index = int(input(" жаз (0-4): "))
#     print(fruits[index])
# except ValueError:
#     print("сан жаз")
# except inputError:
#     print("мындай индекс жок")




# try:
#     n = int(input("Канча сабак:"))

#     grades = []
#     for i in range(n):
#         grade = int(input("Бааны жаз:"))
#         grades.append(grade)
#     average = sum(grades) / n
#     print("Орточо баа:", average)
# except ZeroDivisionError:
#     print("0 санына бөлүгө болбойт")
# except ValueError:
#     print("Сан жаз")



# import random
# жашыруун_сан = random.randint(1, 10)
# аракет_саны = 0

# print("1ден 10гө чейинки санды таап көрүңүз!")

# while True:
#     колдонуучунун_саны = int(input("Сан жазыңыз: "))
#     аракет_саны += 1
#     if колдонуучунун_саны < жашыруун_сан:
#         print("Чоң")  
#     elif колдонуучунун_саны > жашыруун_сан:
#         print("Кичине")
#     else:
#         print(f"Куттуктайбыз! Сиз {аракет_саны} аракетте туура таптыңыз.")
#         break



# import random

# kokustuk_san = random.randint(1, 100)
# print(f"1ден 100го чейинки кокустук сан: {kokustuk_san}")



# import math

# san = float(input("Сан киргизиңиз: "))

# if san >= 0:
#     tamyr = math.sqrt(san)
#     print(f"{san} санынын квадраттык тамыры: {tamyr}")
# else:
#     print("Терс сандан чыныгы квадраттык тамыр чыкпайт!")



# import random

# qupuia_san = random.randint(1, 10)
# boljo = int(input("1ден 10го чейин бир сан тапкыла: "))
# if boljo == qupuia_san:
#     print("Азаматсың! Туура таптың!")
# else:
#     print(f"Таба албай калдың. Мен {qupuia_san} санын ойлогом.")



# import random

# kokustuk_san = random.randint(1, 6)
# print(f"1ден 6го чейинки кокустук сан: {kokustuk_san}")



# import random

# Лотерея = random.randint(100, 999) 
# print(f"Сиздин лотерея номериниз: {Лотерея}")




# import math

# өйдө = math.ceil(7,3)
# ылдый = math.floor(7,3)
# print(f"Өйдө карай бүтүндөнгөнү: {өйдө}")
# print(f"Ылдый карай бүтүндөнгөнү: {ылдый}")




# import random

# p = c = 0
# for _ in range(5):
#     a, b = random.randint(1, 6), random.randint(1, 6)
#     print(a, b)
#     p += a > b
#     c += b > a

# print("Сиз:", p, "Компьютер:", c)




# import math

# N = int(input("N: "))
# K = int(input("K: "))
# print("Куту:", math.ceil(N / K))




# import random

# ok = 0
# for _ in range(5):
#     a, b = random.randint(1, 20), random.randint(1, 20)
#     ok += int(input(f"{a} + {b} = ? ")) == a + b

# print(f"Туура: {ok}/5, {ok / 5 * 100}%")



# import random

# chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$"
# n = int(input("Узундук: "))
# print("".join(random.choice(chars) for _ in range(n)))




# import math

# R = float(input("R: "))
# print("L =", round(2 * math.pi * R, 2))
# print("S =", round(math.pi * R ** 2, 2))




# san1 = float(input("Биринчи санды жазыңыз: "))
# san2 = float(input("Экинчи санды жазыңыз: "))
# san3 = float(input("Үчүнчү санды жазыңыз: "))
# summa = san1 + san2 + san3
# print("Жыйынтыгы:", summa)






# class Student:
#     def introduce(self):
#         print("Мен окуучумун")

# student1 = Student()
# student1.introduce()



# class Cat:
#     def meow(self):
#         print("Мияу!")

# catl = Cat()
# catl.name = "Noni"

# print(f"Мышыктын аты: {catl.name}")
# catl.meow()





# class Phone:
#     def __init__(self, phone):
#         self.phone = phone

#     def call(self):
#         print(self.phone)

# my_phone = Phone("phone1")

# print("Чалуу жүрүп атат")
# my_phone.call()



# class Book:
#     def __init__(self, аталышы, автору, баасы):
#         self.title = аталышы
#         self.author = автору
#         self.price = баасы

#     def маалымат_чыгар(self):
#         print(f"Китеп: {self.title} | Автору: {self.author} | Баасы: {self.price} сом")

# китеп1 = Book("Жүрөктөрдүн ачкычы", "Имам Газали", 850)
# китеп1.маалымат_чыгар()




# class Phone:
#     def __init__(self, маркасы, модели, баасы):
#         self.brend = маркасы
#         self.model = модели
#         self.price = баасы

#     def маалымат_чыгар(self):
#         print(f"Маркасы: {self.brend} | Модели: {self.model} | Баасы: {self.price} сом")

# phone1 = Phone("iPhone", 13, 50000)
# phone1.маалымат_чыгар()




# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def show_info(self):
#         print(f"Товар: {self.name}, Баасы: {self.price} сом")

# product1 = Product("Ноутбук", 65000)
# product2 = Product("Чычкан", 800)

# product1.show_info()
# product2.show_info()



# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def show_balance(self):
#         print("Баланс:", self.balance)

# account = BankAccount("Азамат", 1000)
# account.deposit(500)
# account.show_balance()


# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student1 = Student("Айжан", 16)

# print(student1.name) 
# print(student1.age)   



# class Dog:
#     def bark(self):
#         print("Гав-гав!")

# dog = Dog()
# dog.bark()



# class Greeting:
#     def say_hello(self, name):
#         print("Салам,", name)

# g = Greeting()
# g.say_hello("Нурбек")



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

# acc.balance = -200  
# print(acc.balance)  

# acc.balance = 1500
# print(acc.balance)  
