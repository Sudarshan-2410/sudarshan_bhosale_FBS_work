# WAP to find which numbers are divisible by 7 and multiple of 5 in a given range.

n1 = int(input("Enter Starting Number: "))
n2 = int(input("Enter ending Number: "))

print('Number divisible by 7 and multiple of 5 is: ')

for i in range(1, n2+1):
  
  if(i%7==0 and i%5==0):

    print(i)