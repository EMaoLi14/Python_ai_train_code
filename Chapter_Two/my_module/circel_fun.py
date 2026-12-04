from math import pi
from random import randint
__all__ = ["circle_area","circle_len"]
#计算圆的周长面积
def circle_area(r:float):
    return round(pi*r**2,1)
def circle_len(r:float):
    return round(pi*r**2,1)