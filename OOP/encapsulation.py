# class Car:
#     def __init__(self, model, year,color):
#         self.__year = year
#         self.__model = model
#         self.color = color
#     def start(self):
#         return f"car {self.__model}"
#     def stop(self):
#         return f"what are year the car =  {self.__year}"
# car = Car("BMW", "2000", "blue")
# print(car.start())
# print(car.stop())



#
# class Car:
#     def __init__(self, model , year, color):
#         self.__model = model
#         self.__year = year
#         self.__color = color
#
#
#     def get(self):
#         return f"маалымат алынды  {self.__model}"
#     def get1(self):
#         return f"2 маалымат алынды  {self.__color}"
#
#
#     def set(self, new_model):
#         self.__model = new_model
#         return f"новая модель обнавлен  {self.__model}"
#
#
# car = Car("BMW",2020,"black")
# print(car.get())
# print(car.get1())
# print(car.set("Mers"))
#
# class Student:
#     def __init__(self,name,grade):
#         self.name = name
#         self.__grade = grade
#     def get_grade(self):
#         return self.name ,self.__grade
#
#     def set_grade(self,value):
#         if  1 <= value <=5 :
#             self.__grade = value
#
#         else:
#              return "ошибка оценка должно быть 1-5"
# student = Student("alisa",5)
# print(student.get_grade())
# print(student.set_grade(7))
#
#
# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#     def get_age(self):
#         return   self.__age
#     def set_age(self, age):
#          if  0 <=age<= 120:
#            self.__age = age
#            return "успешно"
#          else:
#              return "некорректный возраст"
# user = User("amina",24)
# print( "имя",user.name ,"возраст",user.get_age())
# print(user.set_age(123))
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#     def get_age(self):
#         return self.__age
#     def set_age(self, value):
#        if  6<=value<=120:
#             self.__age = value
#        else:
#             return "не подхлдящий возраст"
# class Student(Person):
#     def __init__(self, name, age,grade):
#         self.name = name
#         self.__age = age
#         self.__grade = grade
#     def set_grade(self,value):
#       if 1 <= value <=5:
#             self.__grade = value
#       else:
#             return "не подходящий оценка"
#     def info(self):
#         return f"имя:{self.name} Возраст:{self.__age} Оценка:{self.__grade}"
# class Techer(Person):
#     def __init__(self, name, age,subject):
#         self.name = name
#         self.__age = age
#         self.subject = subject
#     def info(self):
#         return f"Учитель:{self.name} Возраст:{self.__age} Предмет:{self.subject}"
# student = Student("Aiperi",22,4)
# techer = Techer("Vera",45,"Русский язык")
# print(student.info())
# print(techer.info())
# print(student.set_age(27))
# print(student.set_grade(5))

#
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#     def set_age(self,value):
#         if 0<value<50:
#          self.__age = value
#         else:
#             return "не подходящий возраст"
#     def get_age(self):
#         return self.__age
#     def info(self):
#         return f"имя:{self.name} возраст:{self.__age}"
# class  Dog(Animal):
#     def __init__(self, name, age,breed):
#         self.name = name
#         self.__age = age
#         self.__breed = breed
#     def get_breed(self):
#         return self.__breed
#     def info(self):
#         return f"имя:{self.name} возраст:{self.__age} порода:{self.__breed}"
# class Tiger(Animal):
#     def __init__(self, name, age,breed,origin):
#         self.name = name
#         self.__age = age
#         self.__breed = breed
#         self.__origin = origin
#     def get_origin(self):
#         return self.__origin
#     def info(self):
#         return f"имя:{self.name} возраст:{self.__age} порода:{self.__breed} регион:{self.__origin}"
# d = Dog("Rex",10,"Бульдщ\ог")
# t = Tiger("Гера",2,"Бельганский","Южная азия ")
# print(d.info())
# print(t.info())











