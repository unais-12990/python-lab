# Q7. Add 'ing' to a string, or 'ly' if it already ends with 'ing'.

s = input("Enter a string: ")

if s.endswith("ing"):
    s += "ly"
else:
    s += "ing"

print(s)
