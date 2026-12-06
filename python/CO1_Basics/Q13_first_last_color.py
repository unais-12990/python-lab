# Q13. Display the first and last colors from comma-separated input.

colors = input("Enter colors separated by comma: ").split(",")
colors = [color.strip() for color in colors]

if colors and colors[0]:
    print("First color:", colors[0])
    print("Last color:", colors[-1])
else:
    print("No colors entered")
