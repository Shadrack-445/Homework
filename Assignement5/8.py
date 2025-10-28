# from graphics import *
# import math


# def slope(dx, dy):
#     if dx == 0: 
#         return None
#     return dy / dx

# def distance(dx, dy):
#     return math.sqrt(dx**2 + dy**2)

# def main():
#     win = GraphWin("Line Segment", 400, 400)
#     win.setCoords(0, 0, 10, 10)

#     p1 = win.getMouse()
#     p2 = win.getMouse()

#     line = Line(p1, p2)
#     line.draw(win)

#     dx = p2.getX() - p1.getX()
#     dy = p2.getY() - p1.getY()

#     m = slope(dx, dy)
#     d = distance(dx, dy)

#     mid_x = (p1.getX() + p2.getX()) / 2
#     mid_y = (p1.getY() + p2.getY()) / 2
#     midpoint = Point(mid_x, mid_y)
#     midpoint.setFill("cyan")
