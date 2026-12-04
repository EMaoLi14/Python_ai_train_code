# #打印*,根据输入的长方形长度m ,宽度n,打印出长方形
# m = int(input("请输入长方形的长度:"))
# n = int(input("请输入长方形的宽度:"))
# for i in range(n):
#     for j in range(m):
#         print("*",end="")
#     print()

# #打印九九乘法表
# for i in range(1,10):
#     for j in range(1,10):
#         if i >= j:
#             print(f"{j}*{i} = {i*j}",end = " ")
#     print()

# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j} * {i}= {j * i}",end="\t")
#     print()

# #根据输入的边长打印直角三角形
# side_length = int(input("请输入直角三角形的边长:"))
# for i in range(1,side_length + 1):
#     for j in range(1,i + 1):
#         print("*", end=" ")
#     print()

# # 倒三角
# side_length = int(input("请输入直角三角形的边长:"))
# for i in range(side_length):
#     for j in range(side_length - i):
#         print("*", end="")
#     print()

# #金字塔
# side_length = int(input("请输入等边三角形的边长:"))
# for i in range(side_length):
#     for j in range(side_length - i - 1):
#         print(" ", end="")
#     for k in range(i + 1):
#         print("*", end=" ")
#     print()

# #直角三角形数字塔
# length = int(input("请输入数字塔长度:"))
# for i in range(1,length + 1):
#     for j in range(1,i + 1):
#         print(f"{j}",end="\t")
#     print()

# # 国际象棋棋盘
# for i in range(8):
#     if i % 2 == 0:
#         for j in range(8):
#             if j % 2 == 0:
#                 print(f"■", end=" ")
#             else:
#                 print("▢", end=" ")
#     if i % 2 == 1:
#         for k in range(8):
#             if k % 2 == 0:
#                 print("▢",end=" ")
#             else:
#                 print("■", end=" ")
#     print()
