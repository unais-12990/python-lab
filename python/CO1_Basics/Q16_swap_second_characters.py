# Q16. Swap the character at position 1 in two strings.

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) < 2 or len(s2) < 2:
    print("Both strings must contain at least two characters.")
else:
    s1_new = s1[0] + s2[1] + s1[2:]
    s2_new = s2[0] + s1[1] + s2[2:]
    print(s1_new + " " + s2_new)
