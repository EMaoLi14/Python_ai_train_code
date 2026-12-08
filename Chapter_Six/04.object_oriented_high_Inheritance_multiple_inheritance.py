"""
继承:描述的是两个类之间的关系,子类继承父类,就可以获取到父类中的属性,方法(只能获取非私有)
方法重写,父类方法无法满足子类需求,同名形式修改方法内部
调用父类方法  super().   父类名.方法(self)
"""
#万类之祖  object

class Car:

    def __init__(self, brand, model, color, owner):
        """
        一辆车所具有的基础属性.
        :param brand: 品牌
        :param model: 型号
        :param color: 颜色
        :param owner: 车主
        """
        self.brand = brand  # 品牌
        self.model = model  # 型号
        self.color = color  # 颜色
        self.__owner = owner  # 车主(私有属性)

    def start(self):
        print(f"{self.__owner}的{self.brand} {self.model} 正在启动...")

    def run(self):
        print(f"{self.brand} {self.model} 正在行驶...")
        self.__control_fuel()

    def stop(self):
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self):
        print(f"{self.brand} {self.model} 正在控制燃油...")

    def get_owner(self):
        return self.__owner[0:1] + "**"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充燃料...")
#燃油车
class FuelCar(Car):
    def charge(self):
        #调用父类方法,方式一
        super().charge()
        #调用父类方法,方式er
        Car.charge(self)
        print(f"打开油箱,咕嘟咕嘟~")

#电车
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在充电...")

class EngineCar(FuelCar):
    pass

if __name__ == '__main__':
    car_1 = FuelCar("benz","S600","黑色","Emao")
    # print(car_1._Car__owner)
    # car_1.start()
    # car_1.run()
    # car_1.stop()
    # print(car_1.get_owner())
    # print(car_1.brand)
    # print(car_1.model)
    # print(car_1.color)
    # car_1._Car__control_fuel()

    car_2 = EngineCar("奇瑞","qq","red","张三")
    print(car_2.__dict__)
    car_2.charge()

    car_3 = ElectricCar("Tesla","model-X","白色","李四")
    car_3.charge()

