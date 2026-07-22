#  Write a program to check whether the triangle is equilateral, isosceles or scalene triangle.

angle1 = int(input('Enter Angle1: '))
angle2 = int(input('Enter Angle2: '))
angle3 = int(input('Enter Angle3: '))

if(angle1 == angle2 == angle3):
  print('The Triangle is Equilateral')

elif(angle1 == angle2 or angle2 == angle3 or angle1 == angle3):
  print('The Triangle is Isosceles')

else:
  print('The Triangle is Scalene')