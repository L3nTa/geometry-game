import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, x, y):
        return math.hypot(self.x - x, self.y - y)

    def distance_from_point(self, point):
        return self.distance(point.x, point.y)

    def falls_in_rectangle(self, lowleft, upright):
        return (lowleft[0] < self.x < upright[0]) and (lowleft[1] < self.y < upright[1])


class Rectangle:
    def __init__(self, lowleft_point, upright_point):
        self.lowleft = lowleft_point
        self.upright = upright_point

    def area(self):
        width = self.upright.x - self.lowleft.x
        height = self.upright.y - self.lowleft.y
        return width * height