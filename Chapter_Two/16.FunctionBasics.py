import math

# #定义函数
# def out_line():
#     print("------------------")
# #调用函数
# out_line()

#定义函数时可根据业务需要,指定参数返回值 return,return只能返回不能输出,输出需要使用print
#函数多个参数之间用","分隔.

# #计算圆面积
# def circle_area(r):  #r:形参(形式参数),定义函数时括里的参数,只能在函数内部使用(局部变量)
#     area = math.pi * r**2
#     return area
# c_area = circle_area(10) #10:实参(实际参数),函数调用时传入的参数
# print(c_area)

# #长方形面积
# def rectangle_area(l,m):
#     area = l * m
#     print(area)  #只要调用函数就会立即输出print里的语句
#     return area
# rectangle_area(20,10)
# r_area = rectangle_area(100,200)
# print(r_area)
#
# #函数3 计算圆面积,周长 -----半径-----> 如果返回值有多个,使用逗号","分隔  round(,保留小数的位数)
# #->tuple[],类型注解,python本身会预测类型,注解属于是一种写进代码的注释
# def circle_area_len(r)-> tuple[float,float]: #r:形参(形式参数),定义函数时括里的参数,只能在函数内部使用(局部变量)
#     area = math.pi * r**2
#     perimeter = 2 * math.pi * r
#     return area, perimeter #多个返回值返回的是元组
# c1 = circle_area_len(10) #10:实参(实际参数),函数调用时传入的参数
# print(type(c1))
# print(f"周长:{c1[1]:.2f},面积:{c1[0]:.2f}")
#
# #还可以用解包写:len,area = circle_area_len(10)


#-------------------函数的说明文档-----------------------
#写在函数开头,用""" """包裹的字符串,用于解释函数的功能参数,返回值等信息,方便调用者清楚函数的具体作用及细节

# #长方形面积
# def rectangle_area(l,m):
#     """
#     根据长方形的长度和宽度,来计算长方形的面积
#     :param l: 长度
#     :param m: 宽度
#     :return: 长方形的面积
#     """
#     area = l * m
#     print(area)  #只要调用函数就会立即输出print里的语句
#     return area
# # help(rectangle_area)
# rectangle_area(20,10)
# r_area = rectangle_area(100,200)
# print(r_area)



