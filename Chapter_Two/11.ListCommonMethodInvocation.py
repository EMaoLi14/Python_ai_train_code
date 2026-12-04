"""
常见方法:append(),列表尾部追加元素
insert(),指定索引前,插入该元素
remove(),移除列表中第一个匹配到的值
pop(),删除指定索引位置元素,默认为最后一个元素,被pop删除的元素会将值返回,可以用变量接收这个值
sort(),对列表进行排序,数据类型必须一致
reverse(),反转列表元素
"""
# s = [56,90,88,65,90,100,209,72,145]
# print(s)
#
# # append()
# s.append(188)
# print(s)
#
# # insert()
# s.insert(2,19)
# print(s)
#
# # remove()
# s.remove(90)
# print(s)
#
# # pop()
# a = s.pop(3)
# print(a)
# print(s)
#
# b = s.pop()
# print(b)
# print(s)
#
# # sort()
# s.sort()
# print(s)
#
# # reserve()
# s.reverse()
# print(s)

# #案例  将用户输入的10个数字,存储到一个列表中,并将列表中的数字进行排序,输出其最小值,最大值和平均值
# list1 = []
# for i in range(10):
#     user_input = float(input("请输入数字:"))
#     list1.append(user_input)
#     list1.sort()
#     print(list1)
# print(f"最小值:{min(list1)},最大值:{max(list1)}") #max()取最大值,min()取最小值
# print(f"平均值:{sum(list1)/len(list1)}") #sum([])列表求和

# #合并两个列表,去重处理
# #
# num_list1 = [19,23,45,19,23,33,67,86,56,34,67,90,3,123]
# num_list2 = [91,43,46,45,89,32,78,66,56,55,866,1]
#
# num_list3 = num_list1 + num_list2
# new_list = []
# for num in num_list3:
#     if num not in new_list:
#         new_list.append(num)
# new_list.sort()
# print(new_list)

# #合并两个列表,去重处理(方法二)
# # 解包:将列表拆开成一个个独立的元素
# # 组包:将多个值合并到一个容器
# num_list1 = [19,23,45,19,23,33,67,86,56,34,67,90,3,123]
# num_list2 = [91,43,46,45,89,32,78,66,56,55,866,1]
# num_list3 = [*num_list1,*num_list2]
# new_list = []
# for num in num_list3:
#     if num not in new_list:
#         new_list.append(num)
# new_list.sort()
# print(new_list)


# #案例1:生成1-20的平方列表
# sqart_list = []
# for i in range(1,21):
#     sqart_list.append(i ** 2)
# print(sqart_list)

# #案例1:生成1-20的平方列表(列表推导式)按一定规则快速生成一个列表的方法 --->语法格式1:[要插入的值 for i in 序列/列表]
# sqart_list = [i ** 2 for i in range(1,21)]
# print(sqart_list)


# #案例2:从如下数字列表中提取所有偶数,并计算其平方,组成新列表
# # (列表推导式)按一定规则快速生成一个列表的方法 --->语法格式2:[要插入的值 for i in 序列/列表 if 条件]
# num_list = [19,23,54,64,87,20,109,232,123,43,26,55,72]
# new_list = [num ** 2 for num in num_list if num % 2 == 0]
# print(new_list)

# #合并下面三个列表 ,并对合并后的列表去重,并排序输出
# list1 = ['A','C','E','M','G','I','A','G','B','N','K']
# list2 = ['H','V','D','R','C','C','U','Y','R','Q','N']
# list3 = ['E','W','I','P','X','Z','T','L','L','F','S']
#
# list_above = list1 + list2 + list3
# new_list = []
# for item in list_above:
#     if item not in new_list:
#         new_list.append(item)
# new_list.sort()
# print(new_list)

# #将下面的列表中能被'3','5'整除的数提出来,获取他们的平方组成新列表
#
# list_num = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
# list_sqarnum = [i ** 2 for i in list_num if i % 3 == 0 or i % 5 == 0]
# print(list_sqarnum)

#将如下列表中的正数提取出来,封装为新列表
list1 = [11,2,4,65,-5,5,-8,-99,523,-44,90,13,-55,16,87,-39]
newList = [i for i in list1 if i >= 0]
newList.sort()
print(newList)













