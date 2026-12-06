# Q7. Compare two lists of integers.

list1 = [1, 2, 3, 4]
list2 = [5, 6, 2, 9]

print("Same length:", len(list1) == len(list2))
print("Same sum:", sum(list1) == sum(list2))

common = set(list1) & set(list2)
print("Common value exists:", len(common) > 0)
