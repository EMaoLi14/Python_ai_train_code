#变量定义  ------解释器会默认推断一个数据的类型
import math

a = 596  #推断为int型
score = 98.5  #推断为 float
hobby = "Python"  #推断为 str
flag = True
pic = None

names = ['A','C','E']
phones ={"2636366","130283939","157839883"}
options = {"count":2,"total":10}
goods = ("手机",2,True)

#变量定义 --->指定类型注解  类型注解只是提示,不会强制约束
a2 : int = 596
score2 :float = 98.5
hobby2 : str = "Python"
flag2 : bool = True
pic2 : None = None

names2 :list[str|int,] = ['A','C','E',111]
phones2 :set[str|int] ={"2636366","130283939","157839883"}
options2 : dict[str,int|float]= {"count":2,"total":10}
goods2 :tuple[str|int|bool|None,...]= ("手机",2,True,None,)  #元组需要指定数据数量(tuple里有几个数据,元组就多长),...表示不限长度

# ----------------函数的类型注解------------------
def circle_area_len(r:float) ->tuple[float,float]:
    return round(math.pi*r**2,1),round(math.pi*2*r,1)
#函数注解用  ->数据类型
al = circle_area_len(6)
print(al)