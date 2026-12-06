# Q8. Find the length of the longest word in a list.

words = input("Enter words separated by space: ").split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest, "Length:", len(longest))
else:
    print("No words entered")
