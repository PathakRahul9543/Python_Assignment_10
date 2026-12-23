# Write a program which accepts one number and prints sum of first N natural numbers.
#-->

Num = int (input("Enter Num Of Choice :"))

sum =0

for i in range(1,Num+1):
    sum = sum + i

print("SUM IS :",sum)