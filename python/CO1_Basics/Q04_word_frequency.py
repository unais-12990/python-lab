# Q4. Count the occurrences of each word in a line of text.

line = input("Enter a line of text: ")
words = line.split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)
