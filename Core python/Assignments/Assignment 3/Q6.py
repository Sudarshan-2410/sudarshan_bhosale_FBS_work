# Write a program to calculate profit or loss.

cp = int(input('Enter Cost Price: '))
sp = int(input('Enter Selling Price: '))

profit = sp-cp
loss=cp-sp

if(sp>cp):
  print('Profit is:',profit)
elif(cp>sp):
  print('loss is:',loss)
else:
  print('No Profit no Loss.')
