# WAP to print all odd numbers until n.

n = int(input('Enter a Number: '))

for i in range(1, n+1):
  
  if(i%2 == 1):
    print(i)