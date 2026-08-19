# Write a program to prompt user to enter userid and password. If Id and
# password is incorrect give him chance to re-enter the credentials. Let him try 3
# times. After that program to terminate.

attempt= 3

while(attempt>0):

  id=input('Enter Userid: ')
  passw=input('Enter Password: ')

  if(id == 'Sudarshan' and passw == '1234'):
    print('Login Successfully...')
    break

  else: 
    attempt= attempt - 1

    if(attempt>0):
      print(f'try again you have only {attempt} attempts remaining.')

    else:
      print('You have reached maximum attempts.')
      print('access terminated for a while.')