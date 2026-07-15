# import keyword

# print(keyword.kwlist)
# print(len(keyword.kwlist))


##Examples 1. Area of rectangle

# length = int(input("length: "))
# breadth = int(input("breadth: "))
# sum = length * breadth

# print(f'area of rectangle {length} multiply into {breadth} is: {sum} ')

# 2. Simple interest

p = int(input("principal interest: "))
r = int(input("rate of interest: "))
t = int(input("time in yrs: "))

# sum = (p * r * t) / 100
# print(sum)

sum = p * r * t

quotient = sum // 100

remainder = sum % 100

print(f"Quotient : {quotient}")
print(f"Remainder : {remainder}")