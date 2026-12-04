# #导入模块
# import my_fun
#
# #使用功能
# print(my_fun.PI)
# print(my_fun.NAME)
#
# my_fun.log_separator1()
# my_fun.log_separator2()

# #导入模块
# from my_fun import log_separator1,log_separator2,PI
#
# #使用功能
# print(PI)
# log_separator2()
# log_separator1()


#__all__ = ["log_separator1","log_separator2","log_separator3","PI"] all里只有这四个功能
#导入模块
from my_fun import *
from my_fun import NAME,log_separator4   #导入NAME后便可正常使用
#使用功能
print(PI)
print(NAME)
log_separator2()
log_separator4()