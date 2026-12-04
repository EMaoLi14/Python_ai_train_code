#from statistics import mean
# # 算术运算符
# print("1 + 1 =",1 + 1) # 加法运算
# print("3 - 2 =",3 - 2) # 减法
# print("3 * 2 =",3 * 2) # 乘法
# print("3 / 2 =",3 / 2) # 除法
# print("3 // 2 =",3 // 2) # 整除,向下取整
# print("10 % 4 =",10 % 4) # 取余/求模
# print("10 ** 4 =",10 ** 4) # 幂指数,乘方
#
# #算数运算符优先级
# print("0.1 + 10 - 3.6 * 4 / 2 ** 2 =",0.1 + 10 - 3.6 * 4 / 2 ** 2) #与正常数学计算规则相同 () -----> ** -----> * / // % -----> + -

# #案例 输入两个数x,y,分别输出x + y,x - y的结果
# x = float(input("请输入x的值:"))
# y = float(input("请输入y的值:"))
#
# print("x + y = ", x + y)
# print("x - y = ", x - y)
# print("x * y = ", x * y)

# #案例1 a,b,c均值
# a = float(input("请输入a的值:"))
# b = float(input("请输入b的值:"))
# c = float(input("请输入c的值:"))
# d = sum([a, b, c])
# print(d)
# print("a,b,c的平均值为:", mean([a,b,c]))

# #案例2 梯形面积
# upper_base = float(input("请输入上底的值:"))
# lower_base = float(input("请输入下底的值:"))
# high = float(input("请输入高的值:"))
# s=(upper_base+lower_base) * high / 2
# print(s)

# #案例3 圆面积
# radius = float(input("请输入圆的半径:"))
# circle_area = 3.14 * radius ** 2
# circumference = 2 * 3.14 * radius
# print(f"圆的面积是:{circle_area},圆的周长是:{circumference}")

# #案例4 身体指数BMI计算(BMI = 体重(kg) / 身高(㎡))
# body_high = float(input("请输入您的身高(m):"))
# body_weigh = float(input("请输入您的体重(kg):"))
# BMI = body_weigh / body_high ** 2
# print(BMI)

# #赋值运算符
# num = 85
#
# num += 10  # num = num + 10
# print("num += 10 后,num = ",num) #95
# num -= 10   # num = num - 10
# print("num -= 10 后,num = ",num) #85
# num *= 10   # num = num * 10
# print("num *= 10 后,num = ",num) #850
# num /= 10   # num = num / 10
# print("num /= 10 后,num = ",num) #85.0
# num //= 10  # num = num // 10
# print("num //= 10 后,num = ",num) #8.0
# num %= 3   # num = num % 10
# print("num %= 10 后,num = ",num) #2.0
# num **= 10  # num = num ** 10
# print("num **= 10 后,num = ",num) #1024.0

# #比较运算符 返回值为True 和 False,表示比较关系是否成立
# print("100 == 100 吗:",100 == 100)   #True
# print("'100' == '100' 吗:",'100' == '100')   #True
# print("100 != 100 吗:",100 != 100)   #False
#
# print("100 < 100 吗:",100 < 100) #False
# print("100 <= 100 吗:",100 <= 100)   #True
#
# print("100 > 100 吗:",100 > 100) #False
# print("100 >= 100 吗:",100 >= 100)   #True

#逻辑运算符 与 and , 或 or , 非 not
# 键盘输入一个整数,判断这个数字是否在10-20之间
num = int(input("请输入一个整数:"))
print(f"{num}在10-20之间:", num >= 10 and num <= 20) # and前后都要成立才能输出 True

# 键盘输入一个整数,判断这个数字是否 不 在10-20之间
num1 = int(input("请输入一个整数:"))
print(f"{num1}不在10-20之间:",num1 < 10 or num1 > 20) # or连接的两端只要有一个成立就是 True

#not取反


