string = "appa"
reverse = ""
for i in string:
    reverse = i + reverse
if reverse == string:
    print("the string is a palindrome")
else:
    print("the string is not a palindrome")
print("string is",string)
print("palindrome of string is:",reverse)
