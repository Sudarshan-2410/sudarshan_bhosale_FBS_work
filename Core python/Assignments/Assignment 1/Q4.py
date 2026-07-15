# Write a program to enter P, T, R and calculate Simple Interest.

P = int(input("enter the principal amount: "))
R = int(input("enter the rate of amount: "))
T = int(input("enter the time: "))

simpleInterest = P*R*T/100

print("Simple interest is ", simpleInterest)