# 采用面向对象的编程思想，开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。具体功能如下:
# 1.添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量,保存该商品信息到购物车。
# 2.修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
# 3.删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
# 4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx， 商品价格：xxx，商品数量：xxx"。
# 5.退出购物车



#定义商品类
class Goods:
    def __init__(self,name,price,num): #商品属性
        """
        商品属性
        :param name: 商品名
        :param price: 商品单价
        :param num: 商品数量
        """
        self.name = name
        self.price = price
        self.num = num

    def __str__(self) -> str:
        return f"商品名称：{self.name}, 商品价格：{self.price},商品数量：{self.num},总价:{self.price*self.num}"

    def update_price(self,price = None,num = None):
        if price is not None:
            self.price = price
        if num is not None:
            self.num = num

#定义购物车类
class ShoppingCart:
    cart_name = "想买啥就买啥的购物车~"
    cart_version = "1.0"
    def __init__(self):
        self.goods_list = []

    def add_goods(self):
        name =input("请输入商品名称:")
        for g in self.goods_list:
            if g.name == name:
                print("该商品已存在,请勿重复添加!")
                return
        price = float(input("请输入单价:"))
        num = float(input("请输入数量:"))
        goods = Goods(name,price,num)
        self.goods_list.append(goods)
        print(f"添加成功{name}")

    def update_price(self):
        name = input("请输入要修改的商品名称:")
        for g in self.goods_list:

            if g.name == name:
                print(f"当前商品信息:{g}")
                price = float(input("请输入修改后单价:"))
                num = float(input("请输入修改后数量:"))
                g.update_price(price,num)
                print(g)
                return
        print("未找到该商品,修改失败!")

    def delete_goods(self):
        name = input("请输入要删除商品名称:")
        for g in self.goods_list:

            if g.name == name:
                self.goods_list.remove(g)
                print("删除成功!")
                return
        print("未找到该商品,删除失败!")
    def list_goods(self):
        for g in self.goods_list:
            print(g)

    def run(self):
        print(f"欢迎使用{ShoppingCart.cart_name}  V{ShoppingCart.cart_version}")

        while True:
            print("""
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
# 1.添加商品    2.修改商品    3.删除商品    4.查询商品    5.退出系统 #    
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #                 
            """)
            choice = input("请输入您要执行的功能(1-5):")
            match choice:
                case "1":
                    self.add_goods()
                case "2":
                    self.update_price()
                case "3":
                    self.delete_goods()
                case "4":
                    self.list_goods()
                case "5":
                    print("感谢使用购物车,欢迎下次光临~")
                    break
                case _:
                    print("输入错误!!请重新输入!!!")



if __name__ == '__main__':
    shopping_cart = ShoppingCart()
    shopping_cart.run()




