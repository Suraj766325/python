#oops:- object oriented programming language
#class:- blueprint 
#object:- instance of the class
# constructor overloading:- normal , default, *args, **kwargs
# method-> classmethod(called by class and object), staticmethod(called by class and object), objectmethod(called by object only)
# method overloading :- normal, default ,*args,**kwargs
# access modifier:- public , private
# Encapsultaion:- getter, setter


# class person:
#     country="india"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# p1=person("suraj",20)
# p2=person("satyam",20)
# print(type(person))
# print(person)
# print(p1.country,p1.name,p1.age)
# print(p2.country,p2.name,p2.age)


# class person:
#     country="india"
#     def __init__(self,name,age,hobby="chess"):
#         self.name=name
#         self.age=age
#         self.hobby=hobby
# p1=person("suraj",20)
# p2=person("satyam",20,"cricket")
# print(p1.country,p1.name,p1.age,p1.hobby)
# print(p2.country,p2.name,p2.age,p2.hobby)


# class person:
#     country="India"
#     def __init__(self,name,age,*args):
#         self.name=name
#         self.age=age
#         self.friends=args
# p1=person("suraj",20,"satyam","naman","piyush")
# p2=person("satyam",20,"suraj","naman","piyush")
# print(p1.country,p1.name,p1.age,p1.friends)
# print(p2.country,p2.name,p2.age,p2.friends)


# class person:
#     country="India"
#     def __init__(self,name,age,**kwargs):
#         self.name=name
#         self.age=age
#         self.extra=kwargs
# p1=person("suraj",20,hobby="chess",friends="satyam")
# p2=person("satyam",20,hobby="cricket",friends="suraj")
# print(p1.country,p1.name,p1.age,p1.extra)
# print(p2.country,p2.name,p2.age,p2.extra)




# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     @classmethod
#     def greet(cls):
#         print("These person are citizen of :",cls.country)
#     @staticmethod
#     def hello():
#         print("hello world")
#     def display(self):
#         print(self.name,self.age)
# person.greet()          #class method-> called by class
# person.hello()          #static method-> called by class
# p1=person("suraj",20)
# p1.greet()              #object method-> called by object
# p1.hello()              #class method-> called by object
# p1.display()            #static method-> called by object




# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def print_total_marks(self,a,b):
#         print("Total marks =",a+b)
# p1=person("suraj",20)
# p1.print_total_marks(100,100)


# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def print_total_marks(self,a,b,c=100):
#         print("Total marks = ",a+b+c)
# p1=person("suraj",20)
# p1.print_total_marks(100,100)
# p1.print_total_marks(100,100,100)


# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def print_total_marks(self,*args):
#         count=0
#         for ele in args:
#             count+=ele
#         print("Total marks =",count)
# p1=person("suraj",20)
# p1.print_total_marks(100,100,100,100,100)


# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def print_total_marks(self,**kwargs):
#         count=0
#         for ele in kwargs.values():
#             count+=ele
#         print("Total marks =",count)
# p1=person("suraj",20)
# p1.print_total_marks(physics=90,chemistry=95,math=100)


# class person:
#     country="India"
#     def __init__(self,name,age):
#         self.name=name
#         self.__age=age
#     def set_age(self,age):
#         self.__age=age
#     def get_age(self):
#         return self.__age
#     def __display(self):
#         print(self.name,self.__age)
# p1=person("suraj",20)
# print(p1.name)
# # print(p1.age)
# p1.set_age(20)
# print(p1.get_age())
# p1._person__display()


# class person:
#     country="India"
#     def __init__(self,name):
#         self.name=name
#     def setAge(self,age):
#         self.age=age
#     def getAge(self):
#         return self.age
#     def setHobby(self,hobby):
#         self.hobby=hobby
#     def getHobby(self):
#         return self.hobby
# p1=person('suraj')
# p1.setAge(20)
# p1.setHobby("chess")
# print(p1.name,p1.getAge(),p1.getHobby())
