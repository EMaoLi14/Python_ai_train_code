import json
# #写入json数据文件
# user = {
#     "name": "张三",
#     "age": 18,
#     "is_student": True,
#     "courses": ["数学", "英语"],
#     "hobby": ["篮球", "足球"]
# }
# with open("recourse/user.json","w",encoding="utf-8") as f:
#     #ensure_ascii=False,默认为True,确保所有输出数据都是ascii码(非ascii码数据会转换为ascii码),设置为False,则输出非ascii码数据
#     # indent=4 会在输出的json数据中添加缩进,格式化操作
#     json.dump(user,f,ensure_ascii=False,indent=4)

#读取json数据文件
with open("recourse/user.json","r",encoding="utf-8") as f:
    user = json.load(f)
    print(user)
    print(type(user))


