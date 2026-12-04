from decimal import Decimal #高精度计算,普通二进制计算浮点数会有精度损失,二级制处理无法表示所有小数
# # 获取键盘上的数据
# name = input("请输入您的姓名:")
# age = input("请输入您的年龄")
# print(f"您的姓名为{name},您的年龄为{age}。")

# #案例 : 银行卡取钱,ATM取款
# # 总金额
# total =10000
# #1. 输入密码
# password = input("请输入您的密码:")
# print(f"您的密码正确:{password}")
# #2. 输入取款金额
# num = input("请输入您的取款金额:")
#
# #3. 计算余额并输出
# print(f"本次取款金额为:{num},取款后余额为:{total - int(num)}")

# #练习:用户输入两个数字,计算两个数字和,输出控制台
# num1 = int(input("请输入第一个加数:"))
# num2 = float(input("请输入第二个加数:"))
# print(f"两个加数和为{num1 + num2}")

#Decimal 应用 ,
num3 = Decimal(input("请输入第一个加数:"))
num4 = Decimal(input("请输入第二个加数:"))
print(f"两个加数和为{num3 + num4}")

