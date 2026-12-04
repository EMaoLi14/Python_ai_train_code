# #字符串基本操作 --->不可变(不能修改值),可以切片.有序性,可迭代(用for遍历)
# s = 'Hello World'
# print(s[0])
# print(s[10])
# print(s[-1])
# print(s[::-1])
# print(s[1:11:])
# print(s[-1:-7:-2])

"""
字符串常用方法:
find();在字符串查找子串,返回第一次出现的索引位置,找不到返回-1
count();统计子串在字符串出现的次数
upper();将字符串中所有字母转为大写
lower();将字符串中所有字母转为小写
split();将字符串按指定分隔符分割封装到一个列表
strip();去除字符串两端空白字符或指定字符
replace();将字符串中的指定字串替换为新的子串
startswith();检查字符串是否以指定字串开头,返回布尔值
endswith();检查字符串是否以指定子串结尾,返回布尔值

"""
#
# s = " Hello World - Nihao-Python "
# #查找子串
# s_find = s.find("World")
# print(s_find)
# s_find_1 = s.find("jjddz")
# print(s_find_1)
# #统计子串在字符串出现的次数
# print(s.count("o"))
# #将字符串中所有字母转为大写
# print(s.upper())
# #将字符串中所有字母转为小写
# print(s.lower())
# #将字符串按指定分隔符分割封装到一个列表
# s_split = s.split("-")
# print(s_split)
# #去除字符串两端空白字符或指定字符
# print(s.strip())
# print(s.lstrip())
# print(s.rstrip())
# print(s.strip("o"))
# #将字符串中的指定字串替换为新的子串
# s_replace = s.replace("o","O")
# print(s_replace)
# #检查字符串是否以指定字串开头,返回布尔值
# print(s.startswith(" "))
# print(s.startswith("H"))
# #检查字符串是否以指定字串结尾,返回布尔值
# print(s.endswith(" "))
# print(s.endswith("o"))
# #字符串不会变
# print(s)

# #案例,邮箱验证格式:用户输入一个邮箱,格式为(包含一个@和至少一个.)输入正确"格式正确",反之,"格式错误"
# mail = input("请输入您的邮箱:")
# if mail.count("@") == 1 and mail.count(".") >= 1:
#     print(f"{mail}是一个合法的邮箱。")
# else:
#     print(f"{mail}是一个非法的邮箱。")
#
# #方式2
# mail = input("请输入您的邮箱:")
# if mail.count("@") == 1 and "." in mail:
#     print(f"{mail}是一个合法的邮箱。.")
# else:
#     print(f"{mail}是一个非法的邮箱。")

# #输入字符串,判断是否为回文(两边对称)
# word = input("请输入文字:")
# word_1 = word.strip()
# if word_1 == word_1[::-1]:
#     print("该文字是回文!",word)
# else:
#     print("请重新输入!")
#
# #将用户输入的10个字符串反转后全部转为大写,记录在列表,将列表内容遍历
# list_1 = []
# for i in range(10):
#     str_1 = input(f"请输入字符串(还剩余{10 - i}个):")
#     str_2 = str_1[::-1].upper()
#     list_1.append(str_2)
# print(list_1)
# for j in list_1:
#     print(j, end=",")
#
#































