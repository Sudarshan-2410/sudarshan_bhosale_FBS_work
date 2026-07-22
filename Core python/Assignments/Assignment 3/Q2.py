# Write a program to input any alphabet and check whether it is vowel or consonant.

char = input('Enter an alphabet: ')

if char in('a','e','i','o','u','A','E','I','O','U'):
  print(f'{char} is Vowel.')

else:
  print(f'{char} is Consonant.')