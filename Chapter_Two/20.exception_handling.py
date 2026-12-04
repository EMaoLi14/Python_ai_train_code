#异常处理
#匹配错误类型
# try:
#     print("##############################")
#     print(my_name)
#     print("##############################")
# except NameError as e: #捕获NameError类型异常
#     print("程序运行错误,请联系管理员~;异常信息:",e)

#其他类型异常
# try:
#     print("##############################")
#     # print(my_name)
#     # print(1/0)
#     print("abc"[10])
#     print("##############################")
# except NameError as e: #捕获NameError类型异常
#     print("程序运行错误,请联系管理员~;异常信息:",e)
#
# except ZeroDivisionError as e:
#     print("程序运行错误,请联系管理员~;异常信息:",e)
# except IndexError as e:
#     print("程序运行错误,请联系管理员~;异常信息:", e)


#
# try:
#     print("##############################")
#     # print(my_name)
#     # print(1/0)
#     print("abc"[10])
#     print("##############################")
#
# except ZeroDivisionError as e:
#     print("程序运行错误,请联系管理员~;异常信息:",e)
# # except IndexError as e:
# #     print("程序运行错误,请联系管理员~;异常信息:", e)
#
#
# # except Exception as e:  #Exception 捕获所有异常
# #     print("程序运行错误,请联系管理员~;异常信息:", e)
#
# finally:  #无论程序是否正常运行,finally代码块中的代码都会正常运行
#     print("资源释放")


def fun1():
    print("fun1...is ...running")
    fun2()

def fun2():
    print("fun3...is ...running")
    fun3()

def fun3():
    print("purple")
    print(my_color)


if __name__ == '__main__':
    try:
        fun1()
    except Exception as e:
        print("程序运行错误,请联系管理员~;异常信息:",e)