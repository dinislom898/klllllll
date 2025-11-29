
# 1.Person klassini yaratish va unga greet() metodini qo‘shish.
# 2.Calculator klassini yaratib, standart qiymat bilan metod yozish.
# 3.Standart qiymat qabul qiluvchi funksiya yozish (def hello(name="Foydalanuvchi")).
# 4.Metod ichida obyektning xususiyatlarini o‘zgartirish bo‘yicha mashq bajarish.
# 5.Bir nechta obyekt yaratib, ularning metodlarini chaqirish.

# class Person:

#     def greet(self,name,salom="salom"):
#         return f"{name},{salom} xush kelibsiz"
    
# name1=Person()
# print(name1.greet("Dinislom"))

# class Calculator:
#     def calculator1(self,son,son1=6):
#         return son*son1

    
# son2=Calculator()
# print(son2.calculator1(4))

# class Hotel:
#      def hotel(self,room,type="lux"):
#           return f"{room} raqamli {type} xona"
    
# xona=Hotel()
# print(xona.hotel(30))

# class Home:
#     def __init__(self,room,qavat,type,design="futuristik"):
#         self.turi=type
#         self.xona=room
#         self.qavat=qavat
#         self.dizayn=design

#     def __str__(self):
#         return f"Mening uiym {self.xona} xona, {self.qavat},{self.turi} uslubda qurilgan, dizayni {self.dizayn}"

# home1=Home(3,6,"Modern",)
# print(home1)

# class Car:
#     def __init__(self,brand,model,color):
#         self.brand=brand
#         self.model=model
#         self.color=color

# car1=Car("Porshe","911 gt3","white")
# car2=Car("Bmw","m2"," red")
# car3=Car("BMW","i8","black")

# print(car1.brand)
# print(car1.model)
# print(car1.color)
# print(car2.brand)
# print(car2.model)
# print(car2.color)
# print(car3.brand)
# print(car3.model)
# print(car3.color)