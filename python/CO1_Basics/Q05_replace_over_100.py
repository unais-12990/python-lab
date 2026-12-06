# Q5. Replace values greater than 100 with 'over'.

n = int(input("How many integers? "))
values = []

for i in range(n):
    x = int(input("Enter value: "))
    values.append("over" if x > 100 else x)

print(values)
