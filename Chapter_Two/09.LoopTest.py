# # • 需求：根据输入的用户名密码执行登录操作，具体要求如下：
# # 1．正确的用户名和密码为admin/666888、zhangsan/123456、taoge/888666
# # 2. 输入用户名和密码进行登录，直到登录成功，程序结束运行；如果登录失败，则继续输入用户名和密码进行登录
# # 3. 输入的用户名和密码不能为空！
# # 4. 登录成功：输出"登录成功，进入B站首页~"
# # 5．登录失败：输出“用户名或密码错误，请重新输入！"
#
# while True:
#     user_name = input("请输入您的用户名:")
#     password = input("请输入您的密码:")
#     if user_name == "" or password == "":
#         print("输入的用户名和密码不能为空！")
#         continue
#     if (user_name == "admin" and password == "666888") or (user_name == "zhangsan" and password == "123456") or (user_name == "taoge" and password == "888666" ):
#         print("登录成功!")
#         break
#     else:
#         print("用户名或密码错误，请重新输入！")

# # 需求：根据输入的用户名密码执行登录操作，具体要求如下：
# # 1．正确的用户名和密码为admin/666888、zhangsan/123456、taoge/888666
# # 2.输入错误5次不再允许操作
# fault = 0
# while fault < 5:
#     user_name = input("请输入您的用户名:")
#     password = input("请输入您的密码:")
#     if user_name == "" or password == "":
#         print("输入的用户名和密码不能为空！")
#         fault = fault + 1
#         print(f"剩余登录机会{5 - fault}")
#         continue
#     if (user_name == "admin" and password == "666888") or (user_name == "zhangsan" and password == "123456") or (user_name == "taoge" and password == "888666" ):
#         print("登录成功!")
#         break
#     else:
#         print("用户名或密码错误，请重新输入！")
#         fault = fault + 1
#         print(f"剩余登录机会{5 - fault}")

# import random
# #猜数字游戏
# # 1.系统随机生成一个数字
# # 2.用户根据提示猜数字,并将猜测的数字输入系统
# # 3.如果猜错,系统给出提示是猜大了还是猜小了,然后继续输入猜的数字
# # 4.如果猜对,系统自动退出,游戏结束
# random_num = random.randint(1, 10)
# while True:
#     user_input = int(input("Enter a number: "))
#     if user_input == random_num:
#         print("Correct!", random_num)
#         break
#     elif user_input > random_num:
#         print("Too high!")
#         continue
#     else:
#         print("Too low!")

# #练习1.将1-1000之间(包含1000)所有5的倍数加起来
# countor = 0
# for i in range(1,11):
#     if i % 5 == 0:
#         countor += i
# print(countor)

#练习2.统计字符串""中含有多少"a","k"
str1 = input("请输入字符串:")
counter_a = 0
counter_k = 0
for i in str1:
    if i == "a":
        counter_a += 1
    if i == "k":
        counter_k += 1
print(f"您输入的字符串中包含{counter_a}个'a',{counter_k}个'k'。")

