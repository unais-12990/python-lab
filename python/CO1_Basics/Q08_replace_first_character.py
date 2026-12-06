# Q8. Replace later occurrences of the first character with '$'.

s = input("Enter a string: ")

if s:
    first = s[0]
    result = first + s[1:].replace(first, "$")
else:
    result = s

print(result)
