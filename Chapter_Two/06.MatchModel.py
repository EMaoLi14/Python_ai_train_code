# #match...case模式匹配:工作日安排
# """
# day = input("请输入今天是星期几(1-7):")
#
# if day == "1":
#     print("周一:工作会议日")
# elif day == "2":
#     print("周二:学习培训日")
# elif day == "3":
#     print("周三:项目开发日")
# elif day == "4":
#     print("周四:代码审查日")
# elif day == "5":
#     print("周五:总结规划日")
# elif day == "6" or day == "7":
#     print("周末:休息日")
# else:
#     print("输入错误!")
# """
# #上面的if 条件判断冗余太多,使用match 更清晰简便
# day = input("请输入今天是星期几(1-7):")
#
# match day:
#     case "1":
#         print("周一:工作会议日")
#     case "2":
#         print("周二:学习培训日")
#     case "3":
#         print("周三:项目开发日")
#     case "4":
#         print("周四:代码审查日")
#     case "5":
#         print("周五:总结规划日")
#     case "6" | "7":
#         print("周末:休息日")
#     case _:
#         print("输入错误!")
# #match...case执行流程:1.计算match指定表达式的值, 2.从上到下依次匹配case,匹配正确执行对应语句,3.全都不匹配执行case_


# # 案例: 计算器:用户可输入两个数以及运算符,实现加减乘除(+ - * /)
# a = float(input("请输入第一个数a:"))
# b = float(input("请输入第二个数b:"))
# com_operator = input("请输入运算符(+,-,*,/)(系统会根据您输入的运算符进行计算,计算顺序为'a 运算符 b'):")
#
# match com_operator:
#     case "+":
#         print(f"运算结果为:{a + b}")
#     case "-":
#         print(f"运算结果为:{a - b}")
#     case "*":
#         print(f"运算结果为:{a * b}")
#     case "/" if b != 0:        # if条件判断可以加在case 后
#         print(f"运算结果为:{a / b}")
#     case _:
#         print("输入错误,请输入正确的运算符(+,-,*,/)")
# # match : 基于某个变量的多个固定值进行分支判断时,可以用
# # if : 条件判断及复杂逻辑判定、范围比较及组合条件时

#练习: 游戏角色控制系统,根据玩家输入的命令,控制角色执行相应动作
action = input("请输入您的指令(上下左右（wasd）,跳（space）,攻击（j）,退出（esc)):")

match action:
    case "W" | "w":
        print("角色向上移动。")
    case "S" | "s":
        print("角色向下移动。")
    case "A" | "a":
        print("角色向左移动。")
    case "D" | "d":
        print("角色向右移动。")
    case " ":
        print("角色跳跃。")
    case "J" | "j":
        print("角色发动攻击。")
    case "ESC" | "esc":
        print("退出游戏。")
    case _:
        print("输入错误,请输入正确命令。")