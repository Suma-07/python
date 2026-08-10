num = int(input("enter a number:"))
if(num<0):
    print("Fibanocci series not possible for -ve numbers")
else:
    first = 0
    second = 1
    for i in range(num):
        print(first)
        next = first+second
        first = second
        second = next
    print("series",next)
