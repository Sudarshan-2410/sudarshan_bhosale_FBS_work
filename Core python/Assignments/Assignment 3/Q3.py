# Write a program to input angles of a triangle and check whether triangle is valid or not.

angle1 = int(input('Enter a Number: '))
angle2 = int(input('Enter a Number: '))
angle3 = int(input('Enter a Number: '))

if(angle1 % angle2 == 0 and angle1 % angle3 == 0):
  print('The given number is Valid for a angle of a Triangle.')

else:
  print('not valid')
