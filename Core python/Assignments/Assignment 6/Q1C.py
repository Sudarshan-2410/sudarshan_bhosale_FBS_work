
for i in range(1, 5):
  for j in range(1, 5-i):
    print(' ', end ='')

  value = 1 
  for j in range(1, i+1):
    print(value, end = ' ')
    value = value * (i - j) // j 
  print() 