# class Users :
#     def __init__(self, name,  surname,age,gender):
#         self.__name = name
#         self.__surname = surname
#         self.__age = age
#         self.__gender = gender
#     def more(self):
#         return "person staring moveing"
from idlelib.debugger_r import close_subprocess_debugger

#     def person(self):
# #         return "person on time slip "
# class Pets:
#     def srart(self):
#         return "Dog voice "
# class Animal:
#     def start(self):
#         return "Cat voice"
# main1 = Pets()
# main2 = Animal()
# print(main1.srart())
# print(main2.start())
#
# class Dog:
#     def sound(self):
#         return "гав гав"
# class Cat:
#     def sound(self):
#         return "мяу мяу "
# class Cow:
#     def sound(self):
#         return "му му му "
# dog = Dog()
# cat = Cat()
# cow = Cow()
# print(dog.sound())
# print(cat.sound())
# print(cow.sound())

# class Circus:
#     def __init__(self,city,year,price ):
#         self.__city = city
#         self.year = year
#         self.__price = price
#     def get(self):
#         return f"Город:{self.__city}"
#     def set(self,price):
#         self.__price = price
#         return f"новый прайс:{self.__price}"
# class Clown(Circus):
#     def __init__(self,city,year,name):
#         self.__city = city
#         self.year = year
#         self.name = name
#     def info(self):
#         return f"Выступать будет:{self.name}"
# class Tiger:
#     def voise(self):
#         return "rrrrr "
# class Bear:
#     def voise(self):
#         return "uuuurrrxxxx "
# c = Circus("Bishkek",2023,600)
# clown = Clown("Bishkek",2002,"Гена")
# t = Tiger()
# bear = Bear()
# print(c.get())
# print(c.set(500))
# print(clown.info())
# print(t.voise())
# print(bear.voise())
#
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def get(self):
#         return self.name, self.age
#     def set(self, age):
#         if age > 0:
#             self.age = age
#         return f"изменено на {self.age}"
# class Dog(Animal):
#     def make_sound(self):
#         return " gav gav "
# class Cat(Animal):
#     def make_sound(self):
#         return "мяу мяу  "
# class Bird(Animal):
#     def make_sound(self):
#         return "кар кар"
# dog = Dog("шарик",12)
# cat = Cat("Муся",14)
# bird = Bird("Гена",16)
# print(dog.name,dog.age,dog.make_sound())
# print(dog.set(2))
# print(cat.name,cat.age,cat.make_sound())
# print(bird.name,bird.age,bird.make_sound())


class Payment:
    def __init__(self, owner,balance):
        self.__owner = owner
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def get_owner(self):
        return self.__owner
    def deposit(self, amount):
        self.__balance += amount
        return f"ваш баланс {self.__balance} пополнено на {amount}"
    def pay(self, amount):
        self.__balance -= amount
        return f"оплата:{amount} остаток:{self.__balance}"
    def info(self):
        return f"имя:{self.__owner} баланс:{self.__balance} "
class CardPayment(Payment):





































