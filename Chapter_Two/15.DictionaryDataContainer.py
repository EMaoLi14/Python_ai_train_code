# #存储键值对(key : value},根据key查找value(key必须是不可变类型(str,int,float,tuple)),没有索引下标
# #键(key)不可重复,可修改(key重复,后面的值会覆盖前面的值)
# dict_1 = {"王琳":654,"李牧完":608,"徐立国":475,"王琳2":476}
# dict_2 = {1:22,1.4:34,(100,): {23},"22":[1,3]}
# print(type(dict_2))
# print(dict_1)
# print(dict_2)
# score = dict_1["徐立国"]
# print(type(score))
# print(score)
# print(type(dict_1["徐立国"]))
# dict_1["徐立国"] = 688  #修改值
# print(dict_1)

"""
增:字典名称[key] = value ,在指定字典中添加key-value键值对
删:字典名称.pop(key),删除指定key,将key对应的value返回
   del字典名称[key],删除指定键值对
改:字典名称[key] = value,修改指定键值对
查:  字典名称[key] = 根据key获取value
    字典名称.get(key) , 根据key获取value
    字典名称.key(),获取所有的key
    字典名称.values,获取所有value
    字典名称.items(),获取所有键值对
"""
# dict_1 = {"小智":675,"小霞":666,"小刚":656,"小黑":{"小流氓":123},"文涛":429}
# print(dict_1)
# # 增:字典名称[key] = value ,在指定字典中添加key-value键值对
# dict_1["芬达"] = 434
# print(dict_1)
# # 删:字典名称.pop(key),删除指定key,将key对应的value返回
# nature_xiaohei = dict_1.pop("小黑")
# print(nature_xiaohei)
# print(dict_1)
# #    del字典名称[key],删除指定键值对
# del dict_1["文涛"]
# print(dict_1)
# # 改:字典名称[key] = value,修改指定键值对
# dict_1["芬达"] = 334
# print(dict_1)
# # 查:字典名称[key] = 根据key获取value
# xiao_gang = dict_1["小刚"]
# print(xiao_gang)
# print(dict_1)
# #  字典名称.get(key) , 根据key获取value
# print(dict_1.get("小刚"))
# print(dict_1)
# # 字典名称.keys(),获取所有的key
# print(dict_1.keys())
# # 字典名称.values,获取所有value
# print(dict_1.values())
# # 字典名称.items(),获取所有键值对
# print(type(dict_1.items()))
# print(dict_1.items())
#
# # 遍历字典
# for i in dict_1.keys():
#     print(f"{i}:{dict_1[i]}")
# for key,value in dict_1.items():
#     print(f"{key}:{value}")
# for item in dict_1.items():
#     print(f"{item[0]}:{item[1]}\n")
# for s in dict_1:
#     print(s,end = " ")
#
# ---------------------------案例---------------------------
"""
开发一个购物车管理系统,实现商品信息的增删改查,系统使用字典结构,通过控制台菜单与用户交互
1,添加购物车,用户根据提示录入商品名称,价格,数量,保存信息到购物车
2,修改购物车,输入要修改的购物车商品名称,提示输入商品价格,数量,输入后修改商品信息
3,删除购物车,根据名称删除购物车中指定商品
4,查询购物车,将购物车中的商品信息展示,格式:"商品名称":xxx,商品价格:xxx,商品数量:xxx"。
退出购物车
"""
#结构 shopping_cart = {"Tiger":{"price":111,"num":1},"mouse":{...}}
shopping_cart = {"萝卜":{"price":5.3,"num":2}}
print("欢迎使用购物车系统!")
print()
print("########## 购物车系统 ##########")
print("#        1. 添加购物车         #")
print("#        2. 修改购物车         #")
print("#        3. 删除购物车         #")
print("#        4. 查询购物车         #")
print("#        5. 退出购物车         #")
print("##############################")

while True:
    user_action = input("请选择要执行的操作(1-5):")
    match user_action:
        case "1": #        1. 添加购物车
            goods_name = input("请输入商品名称:")
            if goods_name in shopping_cart:#如果商品存在则不支持添加,提示信息
                print("该商品已存在,请勿重复添加!")
                continue
            goods_price = float(input("请输入商品价格:"))
            goods_num = int(input("请输入商品数量:"))
            shopping_cart[goods_name] = {"price":goods_price,"num":goods_num}
            print(f"添加商品{goods_name}成功!")

        case "2":#        2. 修改购物车
            goods_name = input("请输入要修改商品的名称:")
            if goods_name not in shopping_cart:# 商品不存在提示信息
                print("该商品不存在,请重新添加!")
                continue
            goods_price = float(input("请输入商品价格:"))
            goods_num = int(input("请输入商品数量:"))
            shopping_cart[goods_name] = {"price":goods_price,"num":goods_num}
            print(f"修改商品{goods_name}成功!")
        case "3": #删除指定商品
            del_goods_name = input("请输入要删除商品的名称:")
            if del_goods_name not in shopping_cart:# 商品不存在提示信息
                print("该商品不存在,请重新添加!")
            else:
                del shopping_cart[del_goods_name]
                print(f"删除商品{del_goods_name}成功!")
        case "4": # 查询购物车,将购物车中的商品信息展示,格式:"商品名称":xxx,商品价格:xxx,商品数量:xxx"。
            print(f"当前您的购物车包含:")
            for goods_name,nature in shopping_cart.items():
                print(f"商品名称:{goods_name},商品价格:{nature['price']},商品数量:{nature['num']}\n")
        case "5":
            print("感谢使用本系统,欢迎下次光临!")
            break
        case _:
            print("输入错误,请重新输入(1-5):")


























