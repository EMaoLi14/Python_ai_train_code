import re
s1 = "18800808878是我的手机号,你记住了吗?我的另一个手机号是18800008888,两个qq号分别是1893762970 和 199844829833452 你记住了吗?邮箱是python666@163.com,请给我发邮件.11"

#正则表达式(*,?,+)
# print(re.findall(r"188.*",s1))  #  * 匹配任意字符零次或多次
# print(re.findall(r"188.?",s1)) #  *? 匹配任意字符零次或多次，但尽可能少的匹配
# print(re.findall(r"188.+",s1)) #  + 匹配任意字符一次或多次

# (\d,{})
# print(re.findall(r"188\d{8}",s1))  # \d{8} 匹配8次任意数字
# print(re.findall(r"299\d{6,9}",s1))  #\d{6,9} 匹配6到9次任意数字
# print(re.findall(r"299\d{5,}",s1))  #\d{5,}匹配5次或更多任意数字

# []
# print(re.findall(r"1[38]\d{8}",s1))  #[38] 第二位数字匹配3或8
# print(re.findall(r"1[^38]\d{8}",s1))  #[^38] 非3,8
# print(re.findall(r"1[3-9]\d{9}",s1))  #[3-9] 第二位数字匹配3到9
# print(re.findall(r"^1[3-9]\d{8}",s1))  #^  表示字符串的开头,第一位必须是1
# print(re.findall(r"\d{11}$",s1))

# print(re.findall(r"\w+@\w+\.\w+",s1))  #\w 匹配任何单词字符(a-z,A-Z,0-9,_,其他语言字符(中文,日文,韩文))----默认行为
# #re.ASCII #\w 匹配任何单词字符(a-z,A-Z,0-9,_)----ASCII行为
# print(re.findall(r"\w+@\w+\.\w+",s1,re.ASCII))  #\w 匹配任何单词字符(a-z,A-Z,0-9,_,其他语言字符(中文,日文,韩文))----默认行为


#注意
s2 = "现作的时间是2026-12-04 10:05:45,今天天气还可以,气温是28度"
print(re.findall(r"\d{4}-\d{2}-\d{2}",s2))
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})",s2))


















