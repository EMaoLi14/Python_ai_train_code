# #if 条件判断,如果分数超过680,就去上清华
# score = 3
# if score >= 680:
#     print("我去读清华大学")
# else:
#     print("我不懂读大学")
# print("-------------------")

# #模拟app登录,账号密码同时输入正确才能进入下一个页面
# ok_account = "123456"
# ok_password = "123456"
# account = input("请输入您的账号:")
# password = input("请输入您的密码:")
# if account == ok_account and password == ok_account:
#     print("登陆成功!")
# if account != ok_account or password != ok_account:
#     print("登陆失败!")

# #else应用,所有if都不成立--->执行else
# ok_account = "123456"
# ok_password = "123456"
# account = input("请输入您的账号:")
# password = input("请输入您的密码:")
# if account == ok_account and password == ok_account:
#     print("登陆成功!")
# else:
#     print("登陆失败!")

# #判断平年闰年
# year = int(input("请输入要判断的年份:"))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("该年份是闰年:",year)
# else:
#     print("该年份是平年")

# #练习1 判断输入的是奇数还是偶数
# num = int(input("请输入要判断奇偶的数:"))
# if num % 2 == 0:
#     print("该数为偶数")
# else:
#     print("该数为奇数")

# #练习2 判断输入年龄是否成年
# age = int(input("请输入您的年龄:"))
# if age >= 18:
#     print("您已成年!耍起")
# else:
#     print("还未成年,老实点夹起尾巴做人")

# #练习3 判断正负
# num = int(input("请输入您要判断正负的数字:"))
# if num > 0:
#     print("正数")
# elif num < 0:
#     print("负数")
# else:
#     print("0没有正负")

# #练习4 判断考试分数是否及格
# score = int(input("请输入您的成绩:"))
# if score >= 60:
#     print("恭喜你及格了!")
# else:
#     print("没及格,下次努力.")


# #if....elif....elif....else
# #用户名,密码为admin/666888 或 root/123456 或 zhangsan/123123,登陆成功,否则登陆失败
# admin = input("请输入用户名:")
# password = input("请输入密码:")
#
# if admin == "admin" and password == "666888":
#     print("登陆成功!")
# elif admin == "root" and password == "123456":
#     print("登陆成功!")
# elif admin == "zhangsan" and password == "123123":
#     print("登陆成功!")
# else:
#     print("登陆失败!")

# # 练习1 根据考试成绩判断等级
# score = int(input("请输入您的成绩:"))
# if score >= 85:
#     print("您的成绩等级为:优秀")
# elif  60 <= score < 85:
#     print("您的成绩等级为:及格")
# else:
#     print("您的成绩等级为:不及格")

# # 练习2 购物折扣计算:
# #     金额 >= 500 : 8折;
# #     300 <= 金额 < 500 : 9折;
# #     100 <= 金额 < 300 : 95折;
# #     金额 < 100 : 原价
#
# money = float(input("请输入您的消费金额:"))
# if money >= 500:
#     print(f"您的消费高于500,为您打8折优惠,您需要支付:{money * 0.8}元")
# elif 300 <= money :
#     print(f"您的消费在300-500区间,为您打9折优惠,您需要支付:{money * 0.9}元")
# elif 100 <= money :
#     print(f"您的消费在100-300区间,为您打95折优惠,您需要支付:{money * 0.95}元")
# else:
#     print(f"您的消费未达优惠区间,您需要支付:{money}元")


# #案例 根据三角形三边长判断三角形类型:等腰,等边,三角形,不构成三角形
# # pass-->空语句,语法占位
# #if 嵌套不要超过 3 层,超过重新写.---不是不行,是人脑跟不上.逻辑不清
#
# a = float(input("请输入三角形a边边长:"))
# b = float(input("请输入三角形b边边长:"))
# c = float(input("请输入三角形c边边长:"))
#
# if a + b > c and b + c > a and a + c > b: # 条件成立,构成三角形
#     if a == b == c :
#         print("该三角形为:等边三角形")
#     elif a == b or b == c or a == c :
#         if a ** 2 + b** 2 == c ** 2 or a ** 2 + c** 2 == b**2 or b **2 + c ** 2 == a**2:
#             print("该三角形为:等腰直角三角形")
#         else:
#             print("该三角形为:等腰三角形")
#     elif a ** 2 + b** 2 == c ** 2 or a ** 2 + c** 2 == b**2 or b **2 + c ** 2 == a**2:
#         print("该三角形为:直角三角形")
#     else:
#         print("该三角形为:普通三角形")
# else:
#     print("不构成三角形")

# 练习 电费计算:输入用电度数,计算电费
#阶梯电价:一档:2880度以下,单价 0.4883; 二档 :2880-4800度,单价 0.5383;三档 :4800以上,单价0.7883
elec_consumption = int(input("请输入本年用电量(度):"))
if elec_consumption < 2880:
    print(f"您的年度电费为{elec_consumption * 0.4883}元")
elif 2880 <= elec_consumption <= 4800:
    print(f"您的年度电费为{2879 * 0.4883 + (elec_consumption - 2879) * 0.5383}元")
else:
    print(f"您的年度电费为{2439.8900 + (elec_consumption - 4800) * 0.7883}元")
