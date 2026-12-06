# Q6. Store first names and count occurrences of 'a'.

names = ["Amal", "Rahul", "Anjali", "Aparna"]
count = sum(name.lower().count("a") for name in names)

print("Occurrences of 'a':", count)
