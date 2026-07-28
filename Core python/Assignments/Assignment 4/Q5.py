# WAP to print Fibonacci series upto n.

n = int(input("Enter Fibonacci Number: "))

a = -1
b = 1
c = 0

for i in range(n):
  c = a + b
  print(c)

  a = b
  c = a