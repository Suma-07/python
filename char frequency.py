string = input("Enter a string: ")

frequency = {}

for i in string:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

for key in frequency:
    print(key, ":", frequency[key])
