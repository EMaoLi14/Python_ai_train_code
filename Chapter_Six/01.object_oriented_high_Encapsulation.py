"""
封装:
将数据(属性)和操作数据的方法绑定在一起,形成一个独立的单元(类),保护数据不被外部访问,通过访问修饰符实现封装.
    1,私有属性:在属性名前加双下划线__
    2,私有方法:在方法名前加双下划线__
注意事项:Python中没有真正的私有机制
"""
class Car:

    def __init__(self,brand,model,color,owner):
        """

        :param brand: 品牌
        :param model: 型号
        :param color: 颜色
        :param owner: 车主
        """
        self.brand = brand      #品牌
        self.model = model      #型号
        self.color = color      #颜色
        self.__owner = owner    #车主(私有属性)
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




if __name__ == '__main__':
    car1 = Car("audi", "A8", "black","emao")
    # print(car1.__dict__)
    # # print(car1.__owner)
    # car1.start()
    # car1.run()
    # car1.stop()
    # # car1.__control_fuel()
    # print(car1.get_owner())
    #_类名--->仍可以访问私有属性,方法

    print(car1._Car__owner)
    car1._Car__control_fuel()