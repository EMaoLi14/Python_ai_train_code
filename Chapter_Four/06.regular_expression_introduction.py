import re
s1 = "18800808878是我的手机号,你记住了吗?我的另一个手机号是18800008888,两个qq号分别是2993762970 和 2398448298 你记住了吗?"
s2 = "我的手机号是18800808878,你记住了吗?我的另一个手机号是18800008888,两个qq号分别是19937629703 和 2398448298 你记住了吗?"

# #match -------从字符串开头开始匹配(只匹配第一个)     -------->返回Match对象
# result = re.match(r"1[3-9]\d{9}",s1)
# print(result.group())   # group()返回匹配到的子串
# print(result.span())    # span()返回匹配到的子串的起始和结束位置
# print(result.start())   # start()返回匹配到的子串的起始位置
# print(result.end())     # end()返回匹配到的子串的结束位置


# #search -------从字符串任意位置开始,匹配第一个匹配项
# result = re.search(r"1[3-9]\d{8}",s2)       #-------->返回Match对象
# print(result.group())   # group()返回匹配到的子串
# print(result.span())    # span()返回匹配到的子串的起始和结束位置
# print(result.start())   # start()返回匹配到的子串的起始位置
# print(result.end())     # end()返回匹配到的子串的结束位置

#findall -------从任意位置开始,返回所有匹配的子串,以列表形式返回
result = re.findall(r"1[3-9]\d{9}",s2)       #-------->返回列表
print(result)
