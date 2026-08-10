# 2. Write a program to calculate simple interest based on Principal, Rate and Time
# (SI = P*R*T/100)

# p = int(input("Enter Principal: "))
# r = int(input("Enter Rate of Interest: "))
# t = int(input("Enter Time: "))

# SimpleInterest = (p * r * t) / 100

# print("Simple Interest =", SimpleInterest)


def simple_interest(P, R, T):
    Si = (P * R * T) / 100
    return Si

P = int(input("Enter Principal: "))
R = int(input("Enter Rate of Interest: "))
T = int(input("Enter Time: "))


Si = simple_interest(P, R, T)
print("Simple Interest =", Si)



