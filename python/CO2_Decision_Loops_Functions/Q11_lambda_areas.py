# Q11. Lambda functions to find areas of a square, rectangle and triangle.

area_square = lambda s: s * s
area_rectangle = lambda length, breadth: length * breadth
area_triangle = lambda base, height: 0.5 * base * height

print("Square area:", area_square(4))
print("Rectangle area:", area_rectangle(4, 5))
print("Triangle area:", area_triangle(4, 6))
