#  Input 5 subject marks from user and display grade(eg.First class,Second class ..)

m1 = int(input('Enter English marks: '))
m2 = int(input('Enter Maths marks: '))
m3 = int(input('Enter Science marks: '))
m4 = int(input('Enter Marathi marks: '))
m5 = int(input('Enter Hindi marks: '))

percentage = (m1+m2+m3+m4+m5)/500 * 100
print('Percentage is', percentage)

if(percentage > 80):
  print('First Class.')
elif(percentage > 70):
  print('Second Class.')
elif(percentage > 50):
  print('Third Class.')
else:
  print('You have Failed.')

