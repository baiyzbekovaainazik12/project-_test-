# class Animal:
#     def __init__(self,voice,organs,colors,ves):
#         self.voice = voice
#         self.colors = colors
#         self.ves = ves
#         self.organs = organs
#     def Animal_voice(self):
#        return "голос"
#     def move(self):
#         return "начать движение"
#     def slip(self):
#         return "спать"
# class Dog(Animal):
#     def __init__(self,voice,organs,colors,ves,name_dog,poroda,gender):
#         self.voice = voice
#         self.colors = colors
#         self.ves = ves
#         self.organs = organs
#         self.name_dog = name_dog
#         self.poroda = poroda
#         self.gender = gender
#     def dog_voice(self):
#         return f"{self.voice}"
#     def move_dog(self):
#         return f"start moveing {self.name_dog}"
#     def slip_dog(self):
#         return "спать"
# dog = Dog( "gaf gaf","brain","black","8kg","Rex","Avcharka","man")
# print(dog.dog_voice())
# print(dog.move_dog())
# #
# # class User:
# #     def __init__(self, walk,sleep,wake_up,talk ):
# #         self.__walk = walk
# #         self.__sleep = sleep
# #         self.__wake_up = wake_up
# #         self.__talk = talk
# #     def wake(self):
# #         return "просыпаться"
# #     def talk(self):
# #         return "разговаривать"
# #     def sleep(self):
# #         return "спать"
# # class Student(User):
# #     def __init__(self,name, age, gender, surname,school):
# #         self.name = name
# #         self.age = age
# #         self.gender = gender
# #         self.surname = surname
# #         self.school = school
# #
# #     def student_surname(self):
# #             return f"Фамилия:{self.surname}"
# #     def student_name(self):
# #         return f"Имя:{self.name}"
# #     def age_stu(self):
# #         return f"возрвст: {self.age}"
# #     def student_gender(self):
# #         return f"Пол:{self.gender}"
# #     def student_school(self):
# #         return f"учиться в  {self.school} школе "
# # student = Student("Amina",15,"woman","Baibolova",34)
# # print(student.student_surname())
# # print(student.student_name())
# # print(student.age_stu())
# # print(student.student_gender())
# # print(student.student_school())
# #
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
#

#
# class Baseclass:
#
#     def sort(self):
#         return "полиморфизм"
# class Main(Baseclass):
#     def sort(self):
#         return "второй полоиморфизм"
#
#
# freame = Baseclass()
# freame2 = Main()
# print(freame.sort())
# print(freame2.sort())















