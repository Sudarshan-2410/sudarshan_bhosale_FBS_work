
import math

length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))
radius = int(input("Enter radius: "))

rectangle_area = length * breadth
rectangle_perimeter = 2 * (length + breadth)

circle_area = math.pi * radius * radius
circle_perimeter = 2 * math.pi * radius

print("Area of Rectangle =", rectangle_area)
print("Perimeter of Rectangle =", rectangle_perimeter)

print("Area of Circle =", circle_area)
print("Perimeter of Circle =", circle_perimeter)
