#定义常量----不会发生变化的数据 定义命名规范全部大写

#__all__:只控制from... import*时,要导入的功能,并不会直接影响直接导入的功能(如from...import 功能)
__all__ = ["log_separator1","log_separator2","log_separator3","PI"]

PI = 3.1415926
NAME = "李鹅毛"

#函数
def log_separator1():
    print("- " * 30)

def log_separator2():
    print("+ " * 30)

def log_separator3():
    print("# " * 30)

def log_separator4():
    print("* " * 30)

#调用
#__name__ :Python的内置变量,表示直接运行当前模块的名字(直接运行当前模块,__name__的值为"__main__" );当该模块被导入时,__name__的值就是模块的名称
#执行当前文件则会执行如下代码,如果被当做模块导入,则不执行

if __name__ == '__main__':
    log_separator1()