# ------------------函数 传参方式---------------------
# #定义函数
# def reg_stu(name,age,gender,city):
#     print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
#     return {"name":name,"age":age,"gender":gender,"city":city}
#
# #1.位置传参 简洁,可读性差,维护难
# stu = reg_stu("张三",18,"男","北京")
# print(stu)
#
# #2.关键字传参 可读性强
# stu_1 = reg_stu(name = "李四",gender = "男",city = "南京", age = 18)
# print(stu_1)
#
# #3.混合传参,先输入位置后写关键字
# stu_2 = reg_stu("王五",12,city = "上海",gender = "女")
# print(stu_2)
#import math



# #默认参数(缺省参数),定义函数时提供了默认值,可以不穿递有默认值的参数,默认参数放在没有默认值的参数列表后面,可以设置多个默认参数
# def reg_stu(name,age,gender,city = "北京"):
#     print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
#     return {"name":name,"age":age,"gender":gender,"city":city}
#
# stu_1 = reg_stu("狗剩",10,"男") #不传时使用默认值
# print(stu_1)
#
# stu_2 = reg_stu("猫猫",3,"女","浙江") #若传入参数,则使用传入的参数
# print(stu_2)

#不定长参数,可变参数(参数个数不确定时使用)
#类型:位置 / 关键字
# # 1.位置,传递的所有匹配的位置参数都会被args变量收集,封装成一个元组-------->处理数量不确定的数据
# def calc_data(*args):  #--->args是约定俗成变量名,并不是关键字,可以使用任意合法变量名
#     min_data = min(args)
#     max_data = max(args)
#     avg_data = sum(args)/len(args)
#     return min_data, max_data, avg_data
# print(calc_data(1, 2, 3,4,98))
# print(calc_data(1, 2, 3,4,98,23,42,24,42,42,42,242,41,765,8,8))

# #2.关键字**kwargs,以键值对形式被kwargs接收,封装为一个字典dict -------处理数量不确定的选项
# def calc_data(*args,**kwargs):#--->args是约定俗成变量名,并不是关键字,可以使用任意合法变量名
# #先位置,后关键字
#     """
#     根据传入的数据,计算这批数据的最小值,最大值,平均值
#     :param args: 不定长位置参数,需要计算的数据
#     :param kwargs: 不定长关键字参数
#     round:保留的小数位个数,round遇到0不会显示,如果小数位超过round规定的位数会按照round规定的保留
#     print:是否打印输出
#     :return:
#     """
#     min_data = min(args)
#     max_data = max(args)
#     avg_data = sum(args)/len(args)
#     if kwargs.get("round") is not None:
#         avg_data = round(avg_data,kwargs.get("round"))
#     if kwargs.get("print"):
#         print(f"最小值:{min_data},最大值:{max_data},平均值{avg_data}")
#     return min_data, max_data, avg_data
#
# calc_data(1, 2, 3,4,98,23,42,24,42,42,42,242,41,765,8,8,print = False)
# print(calc_data(1, 2, 3,4,98,23,42,24,42,42,42,242,41,765,8,round = 2))

# # ------------------------------------函数的参数类型----------------------------
# # 普通参数:数字,布尔.字符串,列表,元组,集合,字典
# # 特殊:函数
#
# def add(x,y):
#     return x+y
# def subtract(x,y):
#     return x-y
#
# def circle_area(r):
#     return math.pi*r**2
#
# def calc(x,y,z,oper,area):
#     return {oper(x,y),round(area(z),2)}
#
# result = calc(10,20,2,oper=add,area=circle_area)
# print(result)
# result = calc(10,20,3,subtract,circle_area)
# print(result)
# print(type(result))

# ----------------以上为命名函数--------------------

# # ------------------------------------------------匿名函数-------------------------------------
# #lambda表达式 参数列表 : 函数体   只能单行不能换行,适用于简单逻辑
# # #命名函数版
# # def out_line():
# #     print("---------------")
#
# out_line = lambda : print("----------")
# out_line()
# add = lambda x,y : x+y   #----------匿名函数会将表达式结果自动返回
# print(add(2,3))#使用情景:函数逻辑单一,只在一个地方使用,简化书写,通常作为高阶函数的参数
# print(type(out_line))
#
# #案例:对下面列表 按照元素字符个数从小到大排序
# data_list = ["C++","C","Python","Java","PHP","Go","JavaScript","Rust"]
# data_list.sort(key = lambda item:len(item), reverse = True) # 匿名函数应用 这里直接 key = len 就可以
# print(data_list)
# data_list.sort(key = lambda item:item[-1]) #按照最后一个字符排序
# print(data_list)
# data_list.sort(key = lambda item:item[-2] if len(item) >= 2 else item[0]) #按照倒数第二个字母排序
# print(data_list)
# data_list.sort(key = lambda x:(x[-1],len(x))) #先按最后一个字母,再按字符串长度
#
# # 案例:定义一个函数,计算输入的值的阶乘
# def factorial(x):
#     if x == 1:
#         return 1
#     else:
#         return  x * factorial(x-1)  #递归调用,函数中自己调用自己  ------------必须有终结点
#
# print(factorial(5))

# 案例2：定义一个用于根据传入的一批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额的函数。
# 具体规则如下：
# 1．优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
# 2. 积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元（且抵扣金额不能超过商品总价，积分只能整百抵扣）。

#第一版: 这个只能实现单个商品计价
# def calc_money(goods_name, goods_price,goods_quantity,goods_fee,**kwargs):
#     all_goods_price = float(goods_price) * float(goods_quantity) +float(goods_fee)
#     if all_goods_price < 5000:
#         print(f"您本次消费{all_goods_price}元。")
#         return all_goods_price
#     else:
#         if kwargs.get("points") > 0 or kwargs.get("discount") > 0 :
#             all_goods_price = float(goods_price) * float(goods_quantity) +float(goods_fee) - kwargs.get("points") * 0.01 - kwargs.get("discount")
#             if all_goods_price < 0:
#                 print("抵扣金额超过上限")
#                 return False
#             else:
#                 print(f"您本次消费{all_goods_price}元。")
#                 return all_goods_price
#
# price_test = calc_money("胡萝卜",10,2,1)
# print(price_test) #小于5000
# aa= calc_money("冰箱",5000,1,1000,points=100,discount=1)
# print(aa) #消费>5000正常抵扣积分
# bb = calc_money("冰箱",5000,1,1000,points=100,discount=6000)
# print(bb) #抵扣大于消费金额


# #第二版,在第一版上加工,将商品名,价格,数量,运费用不定长位置参数代替
def calc_money(*args:tuple[str,float,int],goods_fee=0.0,**kwargs) -> float:
    all_goods_price = [goods[1] * goods[2] for goods in args]
    total_goods_price = float(sum(all_goods_price)) + float(goods_fee)
    points = kwargs.get("points",0)
    discount = kwargs.get("discount",0)
    use_points = points // 100
    if total_goods_price < 5000:
        print(f"您本次消费{total_goods_price}元。")
        return total_goods_price
    else:
        if points > 0 or discount > 0 :
            total_goods_price = total_goods_price - use_points - discount
            if total_goods_price < 0:
                print("抵扣金额超过上限")
                return False
            else:
                print(f"您本次消费{total_goods_price}元。")
                return total_goods_price
        else:
            print(f"您本次消费{total_goods_price}元。")
            return total_goods_price


consume = calc_money(("胡萝卜",2,3),("老鼠药",20,1), goods_fee = 9.9,points=1,discount=0) #小于5000
print(consume)
consume_1 = calc_money(("鸡蛋",5,10),("RTX5090",20000,1),("薯片",4,5),goods_fee=10)#没折扣
print(consume_1)
consume_1 = calc_money(("鸡蛋",5,10),("RTX5090",20000,1),("薯片",4,5),goods_fee=10,points=1)#有折扣,但积分不足100
print(consume_1)
consume_2 = calc_money(("鸡蛋",5,10),("RTX5090",20000,1),("薯片",4,5),goods_fee=10,points=150) #积分大于100,但不整
print(consume_2)
consume_2 = calc_money(("火箭",1000000000,1),("spacex",200000,1),points=10000,discount=200000)
print(consume_2)
















