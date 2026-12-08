from abc import ABC, abstractmethod
import json


#书籍类
class Book:
    def __init__(self, book_id, title,author, total_num):
        self.book_id = book_id  # 书籍编号
        self.title = title  # 书籍标题
        self.author = author  # 作者
        self.total_num = total_num  # 总数量
        self.__available_num = total_num  # 可用数量

    def borrow_book(self):  #借书
        if self.__available_num > 0:
            self.__available_num -= 1  # 可用数量减一
            return True
        return False

    def return_book(self):  #还书
        self.__available_num += 1  # 可用数量加一
        return True

    def get_available_num(self):
        return self.__available_num
#抽象类:是一种只能被继承,不能被直接实例化的类,作用就是规定子类必须实现某些方法,强制子类必须遵循统一的代码规范
#ABC(abstract base class):python中的抽象类,需要继承abc模块中的ABC类

 #会员类
class Member(ABC):
    def __init__(self, member_id, name, password):
        self.member_id = member_id   #会员编号
        self.name = name        #会员姓名
        self.__password = password  # 会员密码
        self.__borrowed_books = []  # 已经借阅书籍列表

    def borrow_book(self, book :Book):
        #判断当前会员借书数量是否达到上限
        if len(self.__borrowed_books) >= self.get_max_borrow_num():
            print(f"会员{self.name}已借书{self.get_max_borrow_num()}本,达到借阅上限,无法借阅!")
            return False

        #判断是否有书可借:
        if book.borrow_book():
            self.__borrowed_books.append(book)
            print(f"会员{self.name}已成功借阅《{book.title}》!")
            return True
        else:
            print(f"借阅失败,图书《{book.title}》已被借完!")
            return False

    def return_book(self,book:Book):
        #判断当前会员是否借有此书
        if book in self.__borrowed_books:
            #还书
            book.return_book()
            self.__borrowed_books.remove(book)
            print(f"会员{self.name}已成功还书《{book.title}》!")
            return True
        else:
            print(f"还书失败,图书《{book.title}》不在会员{self.name}的借阅列表中!")
            return False


    #获取会员最大值借阅数量(子类中实现)
    @abstractmethod  #抽象方法 注解,装饰器 ,描述抽象方法,被描述的方法必须在子类中实现
    def get_max_borrow_num(self) -> int:
        pass

    def get_borrowed_books(self):
        return self.__borrowed_books

    def get_password(self):
        return self.__password

# vip会员类
class VipMember(Member):
    def __init__(self, member_id, name, password, vip_level:int):
        Member.__init__(self,member_id, name, password)
        self.vip_level = vip_level

    def get_max_borrow_num(self) -> int:
        return 6 + self.vip_level

#普通会员类
class NormalMember(Member):
    def get_max_borrow_num(self) -> int:
        return 3

# 图书管理系统类
class LibraySystem:
    def __init__(self):
        self.books = {}         #图书馆藏字典--->{"xx001":Book对象,"xx002":Book对象,...}
        self.members = {}       #图书馆会员字典--->{"N001":Member对象,"N002":Member对象,...}
        self.current_member : Member | None = None  #当前登录会员
        # 加载书籍数据,会员数据
        self.load_books_data()
        self.load_members_data()


    def load_books_data(self):
        #加载books.json文件中的数据
        with open("data/books.json","r",encoding="utf-8") as f:
            books_data = json.load(f)
            for book in books_data :
                self.books[book['编号']] = Book(book['编号'],book['标题'],book['作者'],book['数量'])
            print(self.books)
            print("书籍数据加载成功!")


    def load_members_data(self):
        #加载members.json文件中的数据
        with open("data/members.json", "r", encoding="utf-8") as f:
            members_data = json.load(f)
            for member in members_data:
                if member["卡号"].startswith('N'):
                    self.members[member['卡号']] = NormalMember(member['卡号'], member['姓名'],member['密码'])
                elif member["卡号"].startswith('V'):
                    self.members[member['卡号']] = VipMember(member['卡号'], member['姓名'], member['密码'],member['会员等级'])
            print(self.members)
            print("会员信息数据加载成功!")

    # 登录功能
    def login(self):
        while True:
            # 获取账号,密码
            print("【登录】")
            member_id = input("请输入会员账号:")
            # 判断会员账号是否存在
            if member_id not in self.members:
                print("该会员账号不存在!请重新输入!!!(例:V001,N001)")
                continue
            password = input("请输入会员密码:")
            # 判断密码是否正确
            a = self.members[member_id].get_password
            """
            这里最开始写的是 if self.members[member_id].get_password == password -->永远是false
            get_password 没有加括号 ,没有调用方法,只是把这个方法写在这里,python 允许 一个函数与一个值进行比较,所以不会报错,比较值不同返回False
            定义好的函数可以被赋值给一个变量,然后通过这个变量来调用这个函数,为了记住这个问题,这里用a接收了函数,a等于get_password函数本身
            让a使用括号调用,就等于调用了get_password方法.
            """
            if a() == password:
                print(f"会员 {self.members[member_id].name} 登陆成功!!! ")
                self.current_member = self.members[member_id]
                return True
            else:
                print("会员密码错误!请重新输入!!!")
                continue

    def borrow_book(self):
        # 1.显示当前剩余图书列表
        print("【图书列表】")
        for book in self.books.values():
            print(f"图书编号:{book.book_id},图书名称:{book.title},图书作者:{book.author},剩余数量:{book.get_available_num()}")
        #2.输入借阅的图书编号
        borrow_num = input("请输入您要借阅的图书编号:")
        if borrow_num not in self.books:
            print("您借阅的图书不存在,请输入正确编号!!!")
            return
        self.current_member.borrow_book(self.books[borrow_num])
        # print(f"会员{self.current_member.name}已成功借阅《{self.books[borrow_num].title}》!")


    def return_book(self):
        #1.展示当前会员已借阅书籍列表:
        print("【已借阅书籍列表】")
        borrowed_list: list = self.current_member.get_borrowed_books()
        for book in borrowed_list:
            print(f"图书编号:{book.book_id},图书名称:{book.title}")
        # 2.输入归还书籍编号:
        return_num = input("请输入您要归还的图书编号:")
        has_book = any(b.book_id == return_num for b in borrowed_list)  #生成器表达式:  b.book_id == return_num for b in borrowed_list
        #  any(),只要有一个是True就返回True,与之相对all(),必须全为True才返回True
        if not has_book:
            print("您要归还的图书不存在,请输入正确编号!!!")
            return
        self.current_member.return_book(self.books[return_num])
        # print("====执行归还打印===")
        # print(f"会员{self.current_member.name}已成功归还《{self.books[return_num].title}》!")



    def show_borrowed_book(self):
        borrowed_book = self.current_member.get_borrowed_books()
        if len(borrowed_book) > 0:
            print("已借阅图书列表:")
            for book in borrowed_book:
                print(f"图书编号:{book.book_id},图书名称:{book.title},图书作者:{book.author},剩余数量:{book.get_available_num()}")
        else:
            print("您还未借阅任何图书!")
    #系统主界面
    def run(self):
        if self.login():
            print("欢迎进入图书馆管理系统!")

            while True:
                print("""
--------------------------------------------------------

| 1. 借阅书籍 | 2. 归还书籍 | 3. 查询已借阅列表 | 4. 退出系统 |

--------------------------------------------------------
                """)
                choice = input("请输入您的选择(1-4):")
                match choice:
                    case "1":
                        self.borrow_book()

                    case "2":
                        self.return_book()

                    case "3":
                        self.show_borrowed_book()

                    case "4":
                        print("退出系统!感谢使用本系统!")
                        break
                    case _:
                        print("输入错误!请重新输入!!!")
























if __name__ == '__main__':
   ls = LibraySystem()
   ls.run()



