"""
多态:同一个方法具备不同形态,行为,表现
"""
from pygments.lexers import carbon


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
        # #调用父类方法,方式一
        # super().charge()
        # #调用父类方法,方式er
        # Car.charge(self)
        print(f"打开油箱,咕嘟咕嘟~")

#电车
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在充电...")

class EngineCar(FuelCar):
    pass


#补充燃料函数
def handle_charge(car: Car):  #函数参数类型声明---指定父类型
    car.charge()


if __name__ == '__main__':
    car1 = FuelCar("honda","思域","白色","王五")
    handle_charge(car1)
    car2 = ElectricCar("问界","h9","黑色","张三")
    handle_charge(car2)

