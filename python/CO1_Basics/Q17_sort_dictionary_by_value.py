# Q17. Sort a dictionary in ascending and descending order by value.

d = {"banana": 3, "apple": 5, "mango": 1}

asc = dict(sorted(d.items(), key=lambda item: item[1]))
desc = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))

print("Ascending:", asc)
print("Descending:", desc)
