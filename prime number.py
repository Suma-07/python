num = int(input("enter a number:"))
if(num <= 1):
    print("not a prime number")
else:
    count = 0
    for i in range(1, num+1):
        if num%i == 0:
            count+= 1
    if(count == 2):
        print("prime number")
    else:
        print("not prime")
                
            
