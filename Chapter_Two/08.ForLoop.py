#for 轮询遍历,对一批内容进行处理
# # 遍历 "Hello Python"字符串
# msg = "Hello Python"
# list1 = []
# for i in msg:
#     list1.append(i)
# else:
#     print(list1)
#     print(msg)

# # 遍历从键盘输入的字符串
# msg = input("Enter a message: ")
# for char in msg:
#     print(f"元素:{char}")
# else:
#     print("循环结束,Goodbye")

#基于 for 计算 1-100之间奇数之和
total = 0
for i in range(100):
    if i % 2 != 0:
        total += i
print(total)

#计算 100 - 500 之间所有3的倍数的数字之和
result = 0
for s in range(100,500):
    if s % 3 == 0:
        result += s
print(result)