num = int(input("enter a number:"))
if(num<0):
    print("no factorial for negative numbers")
else:
    fact = 1
    for i in range(1, num+1):
        fact=fact*i
    print("factorial of number is:",fact)
