string = "apple"
vowels = 0
consonents = 0
for i in string.lower():
    if i.isalpha():
        if i in "aeiou":
            vowels += 1
        else:
            consonents += 1
print("count for consonents:",consonents)
print("count for vowels:", vowels)
