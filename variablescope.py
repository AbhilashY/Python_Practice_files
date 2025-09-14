# Variable Scope = Where a varaible is visible and accessible
# Scope resolution = (LEGB) Local --> Enclosed --> Global --> Built - in

# def func1():
#     a = 1      # local to fun1
#     print(a)
#
# def func2():
#     b = 2     # local to fun2
#     print(b)
#
# func1()
# func2()

# def func1():
#     x = 1      # local to fun1
#     print(x)
#
# def func2():
#     x = 2     # local to fun2
#     print(x)
#
# func1()
# func2()

# def func1():
#     x = 1 #enclosed
# #function in a function
#     def func2():
#         x = 2 # local
#         print(x)
#     func2()
# func1()

#Global declaration
# x = 9 # global variable
# def func1():
#     print(x)
#
# def func2():
#     print(x)
#
# func1()
# func2()
# Built - in
from math import e

def func1():
    print(e)
e =3 # global, It takes global first based on order L,E,G,B
func1()

