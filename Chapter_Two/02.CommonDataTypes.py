# #type判断数据类型
# print(type("a"))
# print(type("3.14"))
# print(type(True))
# print(type(False))
# print(type(None))
# print(type(0))
# #isinstance(数据,类型)
# isinstance("a",int)
# print(isinstance("a",int))
# print(isinstance(True,float))
# print(isinstance(False,bool))
# print(isinstance(None,type(None)))

# # 字符串
# # 定义字符串的三种方式
# # 双引号定义
# s1 = ("He"
#       "llo")
# s2 = 'World'
# s3 = """1
#         你好
#         世界
#             1""" #""" 三引号定义多行字符串"""
# print(s1)
# print(s2)
# print(s3)
#
# print(type(s1))
# print(type(s2))
# print(type(s3))

# #单引号定义
# #转义字符 \',\",\n,\t
# ss1 = '\tIt\'s vert \ngood'
# print(ss1)

# #字符串的拼接
# slogan = "111""kkk"
# bbb=1.3
# print(slogan)
# print(f"老鼠{slogan}{bbb:.4f}")
#
# name = "小狗"
# age = 19
# profession = "软件工程"
# hobby = "Java,Python"
#
# print(f"我的名字叫做{name},今年{age}岁,我学习的专业是:{profession},个人爱好是{hobby}。")
# #str----->将非字符串数据类型转为字符串
# age2 = 18.997
# yes =True
# print("我今年"+str(age2)+"了。"+str(yes))

#字符串的格式化--format
# %占位符,完成字符串与变量的快速拼接.(%表示我要占位,s表示将变量转为字符串放入占位位置.)
s1 = "工藤新一"
s2 = "高中生侦探"

print("我的名字叫做%s,是一名%s。"%(s2,s1))
