# import utils.my_fun
#
# utils.my_fun.log_separator4()
# utils.my_fun.log_separator2()
from utils import my_var
# from utils import my_fun,my_var
# my_fun.log_separator4()
# print(type(my_var))
# print(my_var)
#

#注意:如果要通过 from utils import * 的方式导入所有模块,需要在__init__.py文件中添加 __all__=[]
# from utils import *
# my_fun.log_separator4()
# print(my_var.NAME)

#导入一个具体的功能
from utils.my_fun import log_separator4,log_separator2
from utils.my_var import PI
log_separator4()
print(PI)