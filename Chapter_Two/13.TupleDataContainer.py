# #元组(),元素可重复,有序,不可修改.支持访问索引 ,切片
# #注意定义单元素元组加个逗号
# a = (100,)
# print(type(a))
# tuple_1 = (2,8,328)
# print(tuple_1)
# print(tuple_1[0])
# print(tuple_1[::-1])
# print(len(tuple_1))
# print(tuple_1[1:2])
# print(tuple_1[1:3])
#
# #方法:count():统计某元素在元组中出现的次数;index():查找某个元素在元组中第一次出现位置的索引
# tuple_2 = ()
# tuple_3 = tuple()
# print(tuple_2)
# print(tuple_3)
# t1 = (1,44,55,3,2,24,678,44,9,44,4,2,423,342,0)
# print(t1.count(4))
# print(t1.index(4))

# #-----------------组包(将多个值合并到一个容器中)与解包(将容器解开称独立元素)------------
# #组包,定义元组就是在组包
# #不加括号也是元组(正式开发还是要加,防止有bug)
# tp = 1,2,3,4
# print(type(tp))
# #解包
# t1 = (22,43,5,66,55,32,60)
# a,b,c,d,e,f,g = t1
# print(a,b,c,d,e,f,g)
# #拓展组包(*)*表示搜集剩余所有元素,封装到列表
# x,*y,z = 1,2,3,4,5,6
# print(x,y,z)
# o,*p =2,3,4,5,6
# print(o,p)
# *l,m = 3,4,5,6,7
# print(l,m)
# # 拓展解包
# a,*b,c = t1
# print(a,b,c)
# d,*e = t1
# print(d,e)
# *f,g = t1
# print(f,g)
# # h,i = t1 必须有*,too many values to unpack报错
# # print(h,i)
#
# # u,*v,*w,x = t1   #赋值中只允许带一个*

# #a = 10 ,b = 20, 交换两个变量的值
# print("a = 10,b = 20")
# a = 10
# b = 20
# t1 =(a,b)
# b,a = t1  #可以直接简写为  a,b = b,a   赋值语句后面的b,a实际上执行了一次组包
# print("b的值为:",b)
# print("a的值为:",a)
#

# # 三个变量a = 100 b = 200 c = 300, 交换值, 将a, b, c的值赋值给c, a, b, 输出到控制台, a = 200, b = 300, c = 100
# a = 100
# b = 200
# c = 300
# print(f"a = {a}, b = {b}, c = {c}")
# a,b,c = b,c,a
# print(f"重新赋值后:a = {a}, b = {b}, c = {c}")

# -----------------------案例-------------------
"""
根据提供给的学生成绩单,完成需求
    1,计算每个学生的总分,各科平均分,然后一并输出
    2,统计各科成绩最低分,最高分,平均分,输出
    3,查找优秀成绩(>90)的学生,输出名字
"""
#用元组存学生信息
student = (
    ("S001","王琳",85,92,78),
    ("S002","李牧完",92,88,95),
    ("S003","十三",78,85,82),
    ("S004","增牛",88,79,91),
    ("S005","周飞",95,96,90),
    ("S006","王卓",76,72,77),
    ("S007","红产",89,91,98),
    ("S008","蓄力过",100,99,81),
    ("S009","序幕",86,89,98),
    ("S010","遁天",35,60,72)
)

# 1, 计算每个学生的总分, 各科平均分, 然后一并输出
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
for s in student:
    total = sum(s[2:5])
    avg = total/3
    print(f"{s[0]} \t{s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {total} \t {avg:.1f}")
# 2, 统计各科成绩最低分, 最高分, 平均分, 输出
# 2.1获取各科成绩的列表
chinese_score = [s[2] for s in student]
math_score = [s[3] for s in student]
english_score = [s[4] for s in student]
print(chinese_score)
print(math_score)
print(english_score)
# 2.2,统计最低分,最高分,平均分
print(f"""  
    语文最高分:{max(chinese_score)} \t 语文最低分:{min(chinese_score)} \t 语文平均分:{sum(chinese_score)/10}
    数学最高分:{max(math_score)} \t 数学最低分:{min(math_score)} \t 数学平均分:{sum(math_score)/10}
    英语最高分:{max(english_score)} \t 英语最低分:{min(english_score)} \t 英语平均分:{sum(english_score)/10}
            """)
# 3, 查找优秀成绩( > 90)的学生, 输出名字
for s in student:
    if s[2] >= 90 and s[3] >= 90 and s[4] >= 90:
        print(f"{s[1]}是优秀学生")



