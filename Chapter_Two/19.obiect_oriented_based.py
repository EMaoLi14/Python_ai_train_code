#定义类
# class Car:  #--------->不推荐 动态为对象添加属性
#     pass
#
# #创建对象
# car1 = Car()
# #为对象添加属性
#
# car1.color = "red"
# car1.brand = "BMW"
# car1.name = "X5"
# car1.price = 500000

##测试
# print(type(Car))
# print(type(car1.brand))
# print(type(car1))
# print(car1)
# print(car1.__dict__)  #__dict__把对象中的所有属性以字典形式输出
#


# def 定义在类之外叫 函数, 定义在 类内部叫 方法
#__init__ 方法:初始化方法,对象创建后自动调用,主要用于设置对象的初始状态(设置属性)
#self --->表示当前实例对象  与java,js中的this作用相同
class Car:
    wheel = 4   #类属性 ->通过 类名.属性 操作
    tax_rate = 0.1
    def __init__(self,c_color,c_brand,c_name,c_price):#实例属性,通过 实例对象.属性 的方式操作  通过实例查找属性时会先查找实力属性,如果不存在,再查找类属性
        self.c_color = c_color
        self.c_brand = c_brand
        self.c_name = c_name
        self.c_price = c_price
        self.wheel = 2  # 实例对象会先访问这个
        print("Car类的对象初始化完毕,对象属性已添加完毕.")

#实例方法
    def running(self):
        print(f"{self.c_brand}{self.c_name}正在高速行驶...")

    def total_cost(self,discount,rate =0.1):
        """
        计算提车费用,包含两个部分:车价,税费
        :param discount:折扣
        :param rate:税率
        :return: 提车总费用
        """
        total_cost = self.c_price *discount + rate * self.c_price
        return total_cost
    def __str__(self) -> str:
        return f"{self.c_color} {self.c_brand} {self.c_name} {self.c_price}"

    def __eq__(self,other) -> bool:
        return self.c_color == other.c_color and self.c_brand == other.c_brand and self.c_name == other.c_name and self.c_price == other.c_price

    def __lt__(self,other) -> bool:
        return self.c_price < other.c_price

#测试
car_1 =Car("blue","BMW","X7",800000)
print(car_1.c_color)
print(car_1.__dict__)

car_2 = Car("齐马蓝","Benz","E300",450000)
print(car_2.__dict__)
print(car_2)
car_2.running()
car_2.total_cost(discount=2,rate=0.5)
print(car_2.total_cost(discount=0.7,rate=0.2))

print(car_1 == car_2)
print(car_1.wheel)

#通过类名访问类属性
print(Car.wheel)


# ---------------------魔法方法-----------------------
# 魔法方Python中以双下划线开头和结尾的特殊方法,用于定义类的特殊行为，比如：__init__。
# 魔法是不需要我们手动调用的的动用。














