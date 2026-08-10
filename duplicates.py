string = input("enter your string:")
result = ""
for i in string:
    if i not in result:
        result = result + i
print("string without duplicates:",result)

    
