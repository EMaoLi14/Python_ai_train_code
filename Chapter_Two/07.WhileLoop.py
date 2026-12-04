# #打印十遍“人生苦短，我用Python~”
#
# a = 0
# while a < 5:
#     print("人生苦短，我用Python~")
#     a += 1
# else:
#     print("循环结束，执行完毕")
#     print("---------------")

# #打印 1-100 之间所有偶数的和
# #版本 1
# i = 0
# a = 0
# while i <= 100:
#     a += i
#     i += 2
# else:
#     print("循环结束,打印结果------")
# print(a)

# # 版本 2
# total = 0
# i = 1
# while i <= 100:
#     if i % 2 == 0:
#         total += i
#     i += 1
# else:
#     print("循环结束,i = ",i)
# print(total)
# 版本 3(list 实现)
i = 0
a = []
while i <= 100:
    if i % 2 == 0:
        a.append(i)
    i += 1
print(a)
print(sum(a))