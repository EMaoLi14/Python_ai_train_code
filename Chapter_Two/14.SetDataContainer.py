# #集合,元素可以自动去重给,存储不同的元素
# #无序,不可以用索引访问,可修改
# #定义{}
# s1 = {1,4,33,4,5,6,9,8,99}
# #定义空集合 x= set(),不可以{},直接{}是字典dict
# s2 = set()
# print(s1)
# print(type(s2))
# s3 = {33,3,5,4,23,3,45,5,5,5,3,3,7,8,8}
# print(s3)

# ----set常用方法---------
"""
add(),添加元素到集合
remove(),移除集合中指定元素
pop(),随机删除集合中元素并返回,s1 = s.pop()
clear(),情况集合
difference(),求取两个集合的差集
union(),求两个集合的并集
intersection(),求两个集合交集
"""
# s1 = {100,200,300,400,500,600}
# ss1 = {400,5000,600,700}
# # add(),添加元素到集合
# s1.add(1000)
# print(s1)
# # remove(),移除集合中指定元素
# s1.remove(100)
# print(s1)
# # pop(),随机删除集合中元素并返回,s1 = s.pop()
# s2 = s1.pop()
# print(s2)
# print(s1)
# # clear(),清空集合
# s1.clear()
# print(s1)
# s11 ={900,400,300,500,1900}
# print(s11)
# # difference(),求取两个集合的差集
# s3 = s11.difference(ss1)
# print(s3)
# # union(),求两个集合的并集
# s4 = s11.union(ss1)
# print(s4)
# # intersection(),求两个集合交集
# s5 = s11.intersection(ss1)
# print(s5)
#
#

# --------------案例---------------
"""
根据学生选课情况:
1,同时找出选修了法语和艺术的学生
2,找出同时选修了所有4门课的学生
3,找出选修了足球,但没有选秀篮球的学生
4,统计每一个学生选修的课程数量
"""
#选修足球的名单
football_set = {"王琳","增牛","徐立国","遁天","天云子","韩立","李飞宇","武丑","子陵"}
#选修篮球的名单
basketball_set = {"张铁","模具人","王琳","江老道","增牛","王珊","韩立","天云子","李华宇","李飞宇","云飞"}
#选修法语的名单
french_set = {"序幕","王卓","十三","虎跑","江老道","天云子","红蝶","李飞宇","韩立","增牛"}
#选修艺术的名单
art_set = {"遁天","天云子","韩立","虎跑","江老道","子陵"}

# 1,同时找出选修了法语和艺术的学生
# 1.1 方式一
fa_set = french_set.intersection(art_set)
print(fa_set)
# 1.2 方式二  & 与(求交集)  | 或(求并集)
print(french_set & art_set)

# 2,找出同时选修了所有4门课的学生
print(art_set.intersection(football_set, basketball_set, french_set))

print(f"同时选修了所有4门课的学生:{french_set & art_set & basketball_set & football_set}")

# 3,找出选修了足球,但没有选秀篮球的学生  "-" 前面的集合对后面的集合求差集
print(f"选修了足球,但没有选秀篮球的学生:{football_set.difference(basketball_set)}")
print(f"选修了足球,但没有选秀篮球的学生:{football_set - basketball_set}")
#3.1 集合推导式  快速构建集合,语法{ 被添加数据 for i in set1 if条件判断 }
fb_set = {i for i in football_set if i not in basketball_set}
print(f"选修了足球,但没有选秀篮球的学生:{fb_set}")

# 4,统计每一个学生选修的课程数量
#4.1 获取学生名单,取并集
student_set = basketball_set | football_set | fb_set | art_set
print(student_set)
#4.2 获取学生选修课程数量
student_list = [*football_set, *basketball_set, *art_set,*french_set]
for s in student_set:
    print(f"{s} \t 选修了 \t {student_list.count(s)}门课程.")

