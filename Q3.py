# Write a program which accepts one number and prints factorial of that number.
#-->


Num = int(input("Enter a number :"))

fact = 1

for i in range(1,Num +1 ):
    fact = fact*i

    print("Fact is :",fact)
