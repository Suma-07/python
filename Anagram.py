string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if sorted(string1.lower()) == sorted(string2.lower()):
    print("Anagram")
else:
    print("Not Anagram")
