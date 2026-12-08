"""
多态:
鸭子类型(Duck Typing):如果它走路像鸭子,叫起来 像鸭子,那么它就是鸭子
鸭子类型, 关注 对象的 行为(有什么方法),而不是对象的类型 (属于什么类)

"""
class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Dog:{self.age}岁的{self.name} 正在游泳...")


class Duck:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Duck:{self.age}岁的{self.name} 正在游泳...")


class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Cat:{self.age}岁的{self.name} 正在游泳...")


def swimming_duck(duck : Duck):
    duck.swimming()




if __name__ == '__main__':
    dog1 = Dog("旺财",3)
    duck1 = Duck("嘎嘎",5)
    cat1 = Cat("喵喵",4)
    swimming_duck(dog1)
    swimming_duck(duck1)
    swimming_duck(cat1)  #鸭子类型不需要继承,只要有对应的方法,就能使用

