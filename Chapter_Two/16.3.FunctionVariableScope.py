#变量的作用域指的是变量的作用范围,标识这个变量在哪里可以用,在哪不能用
#全局变量,函数之外定义的变量(在整个文件中都可以使用,包括函数内,通常定义在顶部);
# 局部变量,包裹在函数内部(函数内部访问,其他地方无法访问,函数执行后会自动销毁其内部局部变量)
# num =100
# def circle_area(radius):
#     pi = 3.14
#     area = pi * radius * radius
#     # num = 100 #局部变量num
#     # print(num)
#     # num = 10000 #局部变量num
#     print(num) #此num是全局变量num
#     return area
#
# c_area = circle_area(10)
# print(c_area)
#
# print(num)

# ----------------------global关键字--------------

# #global关键字,明确告诉python解释器,在函数中要使用全局变量,使得可以在函数内部修改全局变量的值
# num_1 =  100
# def func():
#     global num_1
#     num_1 = 1000
#     print(num_1)
#
# c= func()
# print(type(c))
# print(num_1)
#
# #尽量避免在函数中使用全局变量,因为会使代码难以维护和调试
# #考虑使用函数参数和返回值来传递数据,而不是以来全局变量
# #global主要用在程序的状态,配置和计数器等场景
