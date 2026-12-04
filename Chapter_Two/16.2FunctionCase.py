# # 1.定义一个函数：根据传入的底和高计算三角形面积的函数 (三角形面积= 底*高/ 2)。
# def triangle_area(b,h):
#     return 1/2 * b * h
# # 2. 定义一个函数：计算传入的字符串中元音字母的个数(元音字母为 aeiouAEIOU)。
# def count_vowels(v):
#     """
#     计算传入的字符串中元音字母的个数,(元音字母为 aeiouAEIOU)
#     :param v: 传入的字符串
#     :return:元音字母的个数
#     """
#     count = 0
#     for c in v:
#         if c in 'aeiouAEIOU':
#             count += 1
#     return count
# s = input("Enter a string:")
# result = count_vowels(s)
# print(result)
#
#
#
#
#
#
# # 3.定义一个函数：计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分(保留1位小数)，并返回。
# def calculate_score(score_list):
#     """
#     计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分(保留1位小数)
#     :param score_list: 分数列表
#     :return:最高分、最低分、平均分
#     """
#     max_score = max(score_list)
#     min_score = min(score_list)
#     avg_score = round(sum(score_list) / len(score_list),1)
#     return max_score, min_score, avg_score
# s_score = [373,344,554,2342,245,5525,2355,24,1,44]
# print(calculate_score(s_score) )


# # 1.定义一个函数，根据传入的分数，计算对应的分数等级并返回。
# # 分数 >= 90:A
# # 分数 >= 75:B
# # 分数 >= 60:C
# # 分数 < 60:D
#
# def grade_assessment(sccore):
#     if sccore >= 90:
#         return "A"
#     elif sccore >= 75:
#         return "B"
#     elif sccore >= 60:
#         return "C"
#     else:
#         return "D"
#
# print(grade_assessment(90))
# print(grade_assessment(75))
# print(grade_assessment(7))
#
#
# # 2.定义一个函数，用于判断一个字符串是否是回文串，返回bool值。
# # 把字符串反转，如果和原字符串相同，就是回文串。 (如"level","radar","黄山落叶松叶落山黄")
# def judge_palindrome(n):
#     if n[::] == n[::-1]:
#         return True
#     else:
#         return False
# print(f"该字符串是否为回文 {judge_palindrome("12334321")}。")


# # 3.定义一个函数：完成时间转换功能，将传入的秒转换为小时、分钟、秒。
# def second_trans_time(second):
#     hour = int(second // 3600)
#     remain = second % 3600
#     minute = int(remain // 60)
#     sec = remain % 60
#     return hour, minute, sec
# second =int(input("Enter the second: "))
# hour, minute, sec = second_trans_time(second)
# print(f"{second}秒等于:{hour}时{minute}分{sec}秒")
#
# # 4.定义一个函数：根据传入的三角形三个边的边长，判定三角形的类型(等边、等腰、普通，或者不能构成三角形)。
# def determine_triangle(a, b, c):
#     """
#     根据传入的三角形三个边的边长，判定三角形的类型(等边、等腰、普通，或者不能构成三角形)。
#     :param a: 边长
#     :param b: 边长
#     :param c: 边长
#     :return: 输入的三角形的边长
#     """
#     if a + b > c and b + c > a and a + c > b:  # 条件成立,构成三角形
#         if a == b == c :
#             print("该三角形为:等边三角形")
#         elif a == b or b == c or a == c :
#             if a ** 2 + b** 2 == c ** 2 or a ** 2 + c** 2 == b**2 or b **2 + c ** 2 == a**2:
#                 print("该三角形为:等腰直角三角形")
#             else:
#                 print("该三角形为:等腰三角形")
#         elif a ** 2 + b** 2 == c ** 2 or a ** 2 + c** 2 == b**2 or b **2 + c ** 2 == a**2:
#             print("该三角形为:直角三角形")
#         else:
#             print("该三角形为:普通三角形")
#     else:
#         print("不构成三角形")
#     return a, b, c
# determine_triangle(1, 1, 3)
# determine_triangle(1, 2, 3)




