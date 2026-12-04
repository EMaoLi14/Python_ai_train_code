# 采用面向对象的编程思想， 完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互，具体的功能如下:
# 1.添加学生成绩：根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
# 2.修改学生成绩：根据输入的学生姓名，修改对应的学生成绩
# 3.删除学生成绩：根据输入的学生姓名，删除对应的学生成绩
# 4.查询指定学生成绩：根据输入的学生姓名，查找对应的学生成绩，并输出
# 5.展示全部学生成绩：展示出系统中所有学生的成绩


# 采用面向对象的编程思想,完成教务管理系统的开发。 教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互, 具体的功能如下
# 1.添加学生成绩:根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
# 1.1 输入学生姓名、语文成绩、数学成绩、英语成绩
# 1.2检查学生姓名是否己存在,如果学生不存在，再添加（存在则,不添加
# 1.3 验证成绩范围（0-100分）
# 1.4 创建学生对象并添加到系统
# 2.修改学生成绩:根据输入的学生姓名,修改对应的学生成绩
# 2.1 输入要修改的学生姓名
# 2.2 根据姓名查找该学生,显示该生当前成绩信息
# 2.3 输入新的语文、数学、英语成绩
# 2.4 更新学生成绩数据
# 3.删除学生成绩:根据输入的学生姓名,删除对应的学生成绩
# 4. 查询指定学生成绩:根据输入的学生姓名,查找对应的学生成绩,并输出
# 4.1 输出格式为：“姓名:张三 / 语文:85 / 数学:90 | 英语:88 /总分:263
# 5.展示全部学生成绩:展示出系统中所有学生的成绩

#学生类:
class Student:
    def __init__(self,name:str,age:int,ch_score:float,ma_score:float,en_score:float):
        """
        学生信息
        :param name: 名字
        :param age: 年龄
        :param ch_score:语文成绩
        :param ma_score: 数学成绩
        :param en_score: 英语成绩
        """
        self.name = name
        self.age = age
        self.ch_score = ch_score
        self.ma_score = ma_score
        self.en_score = en_score

    def __str__(self) -> str:
        return f"姓名:{self.name} | 年龄:{self.age} | 语文:{self.ch_score} | 数学:{self.ma_score} | 英语:{self.en_score} | 总分:{self.ch_score+self.ma_score+self.en_score}"

    #修改学生成绩
    def update_score(self,ch_score = None,ma_score = None,en_score = None):
        if ch_score is not None:
            self.ch_score = ch_score
        if ma_score is not None:
            self.ma_score = ma_score
        if en_score is not None:
            self.en_score = en_score

#教务管理系统
class EduManagement:
    system_version = "1.0"
    system_name = "教务管理系统"

    def __init__(self):
        self.student_list = []   #列表,记录在校学生的成绩信息

#添加学生成绩
    def add_student_score(self):
        name = input("请输入学生姓名:")

        #判断学生姓名是否存在,重复则不添加
        for s in self.student_list:
            if s.name == name:
                print(f"该学生已经存在,添加失败!")
                return
        age = int(input("请输入学生年龄:"))
        chinese = float(input("请输入学生语文成绩:"))
        math = float(input("请输入学生数学成绩:"))
        english = float(input("请输入学生英语成绩:"))
        #判断分数是否再(0-100)之间   :
        if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
            stu  = Student(name,age,chinese,math,english)
            self.student_list.append(stu)
            print("学生信息添加成功!")
        else:
            print("请输入正确成绩(0-100)!")


    #修改学生成绩
    def update_student_score(self):
        name = input("请输入要修改的学生姓名:")
        #根据学生姓名找到该学生
        for s in self.student_list:
            if s.name == name:
                print(f"当前成绩{s}")
                age = int(input("请输入修改后学生年龄:"))
                chinese = float(input("请输入修改后学生语文成绩:"))
                math = float(input("请输入修改后学生数学成绩:"))
                english = float(input("请输入修改后学生英语成绩:"))
                s.age = age
                #判断分数是否在0-100
                if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
                    s.update_score(chinese,math,english)
                    print("学生修改添加成功!")
                    print(f"修改后成绩{s}")
                    return
                else:
                    print("请输入正确成绩(0-100)!")
                    return
        print("未找到该学生,修改失败~")

    #删除学生成绩

    def delete_student_score(self):
        name = input("请输入要删除的学生姓名:")
        for s in self.student_list:
            if s.name == name:
                self.student_list.remove(s)
                print("学生信息删除成功!")
                return
        print("未找到该学生,删除失败~")
    #查询指定学生成绩
    def query_student_score(self):
        name = input("请输入要查询的学生姓名:")
        for s in self.student_list:
            if s.name == name:
                print(f"学生信息:{s}")
                return
        print("未找到该学生,查询失败~")
    #展示全部学生成绩
    def list_student_score(self):
        for s in self.student_list:
            print(s)
    def run(self):
        print(f"欢迎使用教务管理系统~ V{EduManagement.system_version}")

        while True:
            print("""
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
    # 1.添加学生    2.修改学生    3.删除学生    4.查询指定学生    5.查询所有学生    6.退出系统 #    
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #     
            """)
            try:
                choice = input("请输入要执行的功能(1-6):")
                match choice:
                    case "1":
                        self.add_student_score()
                    case "2":
                        self.update_student_score()
                    case "3":
                        self.delete_student_score()
                    case "4":
                        self.query_student_score()
                    case "5":
                        self.list_student_score()
                    case "6":
                        print("感谢您使用本系统,下次再见!!")
                        break
                    case _:
                        print("输入错误!!!请重新输入(1-6)!")
            except ValueError as e:
                print("输入数据错误!!请重新输入!!!",e)
            except Exception as e:
                print("程序运行出错,请重新选择~",e)


#测试
if __name__ == '__main__':
    edu = EduManagement()
    edu.run()




















#测试
# if __name__ == '__main__':
#     stu1 = Student("张三",12,90,88,50)
#     print(stu1)
#     stu1.update_score(ch_score=96)
#     print(stu1)
