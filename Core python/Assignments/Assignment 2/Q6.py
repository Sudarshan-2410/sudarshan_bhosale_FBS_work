# WAP to calculate total salary of employee based on basic, da=10% of basic,
# ta=12% of basic, hra=15% of basic.

# Input basic salary
basic = float(input("Enter the basic salary: "))

# Calculate allowances
da = 0.10 * basic      # 10% of basic
ta = 0.12 * basic      # 12% of basic
hra = 0.15 * basic     # 15% of basic

# Calculate total salary
total_salary = basic + da + ta + hra

print("Basic Salary =", basic)
print("DA =", da)
print("TA =", ta)
print("HRA =", hra)
print("Total Salary =", total_salary)