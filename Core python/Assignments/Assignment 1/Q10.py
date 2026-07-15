# Write a program to calculate area of an equilateral triangle.

import cmath
side = int(input('enter the side: '))

Area = (cmath.sqrt(3) / 4) * side ** 2

print(f'Area of Equilateral Triangle is {Area}. ')