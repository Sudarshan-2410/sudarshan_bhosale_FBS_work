# 2. Enter number of students from user. For those many students accept marks of 5
# subject marks from user and calculate percentage. Display all percentage and
# average percentage of students.


num = int(input('Enter number of Students: '))
temp = num

totalpercentage=0

while(temp>0):
  s1= int(input('Enter first Subject marks: '))
  s2= int(input('Enter Second Subject marks: '))
  s3= int(input('Enter Third Subject marks: '))
  s4= int(input('Enter Fourth Subject marks: '))
  s5= int(input('Enter Fifth Subject marks: '))

  percentage=((s1+s2+s3+s4+s5)/500) * 100

  print('percentage of student is', percentage)

  totalpercentage=totalpercentage + percentage

  temp=temp-1

average= totalpercentage/num
print('average percentage of students is: ',average)