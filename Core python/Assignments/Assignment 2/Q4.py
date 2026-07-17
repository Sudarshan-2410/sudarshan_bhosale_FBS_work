# write a program to calculate area of triangle and rectangle.

# Area of Triangle
base = int(input("Enter the base of the triangle: "))
height = int(input("Enter the height of the triangle: "))

triangle_area = 0.5 * base * height

print("Area of the triangle =", triangle_area)

# Area of Rectangle
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

rectangle_area = length * width

print("Area of the rectangle =", rectangle_area)