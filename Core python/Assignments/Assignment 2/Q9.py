# Write a program to swap two numbers without using third variable.

x = int(input("Enter first Number: "))
y = int(input("Enter second Number: "))

print(f'Before swapping: x = {x}, y = {y}.')
x , y = y, x   # python technique

print(f'After swapping: x = {x}, y = {y}.')