# Write a program to enter P, T, R and calculate Compound Interest.

Pri_amt = int(input("Enter Principal Amount: "))
Rate = int(input("Enter Rate of Interest: "))
Time = int(input("Enter Time in years: "))

amount = Pri_amt * (1 + Rate / 100) ** Time
Com_Interest = amount - Pri_amt

print("Amount is = ", amount)
print("Compound Interest is ", Com_Interest)
