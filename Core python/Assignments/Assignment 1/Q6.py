# Write a program to input two angles from user and find third angle of the triangle.

angle1 = int(input('enter the angle1: '))
angle2 = int(input('enter the angle2: '))

angle3 = 180 - (angle1 + angle2)

print(f'The third angle of the triangle is {angle3}')