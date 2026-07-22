# Write a program to check if given 3 digit number is a palindrome or not.

num = int(input('Enter a three digit number: '))

if(num>=100 and num<=999):
  first=num//100
  last=num%10

  if(first == last):
    print(f'{num} number is Palindrome Number.')
  else:
    print(f'{num} is not an palindrome number.')

else:
  print('Please enter a valid 3 digit number.')