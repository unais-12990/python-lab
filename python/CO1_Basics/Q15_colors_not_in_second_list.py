# Q15. Print colors in list1 that are not in list2.

color_list1 = ["red", "green", "blue", "white", "black"]
color_list2 = ["black", "yellow", "white"]

result = [color for color in color_list1 if color not in color_list2]
print(result)
