# Write a program to check if user has entered correct userid and password.

userid = input('Enter Userid: ')
password =int(input('Enter Password: '))

idd = 'sb2410'
passw = 12345
if(userid == idd and password == passw):
  print('Login Successfully...')
else:
  print('You have entered wrong Userid or Password.')