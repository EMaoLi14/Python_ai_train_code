# # 字面量写法
# print(100)#整数(int)
# print(3.14)#浮点数(float)
# print(True)#布尔(bool)
# print(False)#布尔(bool)
# print("hello world")#字符串(str)
# print("hello python")#字符串
# print("hello ---------")#字符串
# print(None)#空值(None Type)
#
# #布尔类型本质也是整数int
# print(True + 1)
# print(True - 1)
# print(True * 1)
# print(True / 1)
# print(True // 1)
# print(True % 1)
# print(True ** 4)
# print(True == False)

# #变量的写法,变量指存储数据的容器(空间),而不是指容器里存的数据。
# #Python是动态语言,一个变量可以存储不同类型的数据(但开发项目中,推荐只储存一种类型的数据)
# num = 1433223
# print(num)
# print(num + 1)
# print(f"{num - 1} \n")
# num += 2
# print(num)
# print(num - 1)
#
# num = "OK"
# print(num)
#
# num = True
# print(num)
# num = False
# print(num)

# # 案例
# base = 20.7# 基础播放量
# increase = 50#每月新增播放量
# print(f"未来第一个月新增播放量,{base + increase}")
# print(f"未来第二个月新增播放量,{base + increase *2}")

# 案例 - 升级: 一次性定义多个变量
base,increase = 20.7,50 # 基础播放量 ,每月新增播放量
print(f"未来第一个月新增播放量,{base + increase}")
print(f"未来第二个月新增播放量,{base + increase *2}")


#标识符
true = 1
print("true")
#标识符命名规范,变量
# 1.见名知意
# 2.多部分使用下划线连接
# 3.英文字母全部小写

#案例1,交换a = 10,b = 20 的值
# a,b = 10,20
# c = b
# b = a
# a = c
#
# print(a,b)

#练习1 三个变量a = 100 b = 200 c = 300,交换值,将a,b,c的值赋值给c,a,b,输出到控制台,a = 200,b = 300,c = 100

a,b,c = 100,200,300
d = a
a = b
b = c
c = d
print(a,b,c)
print("a",a)
