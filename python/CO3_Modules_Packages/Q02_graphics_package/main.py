# Q2. Demonstrate selective import, wildcard import and module import.

# 1. Selective import
from graphics.rectangle import area as rect_area
print("Rectangle area:", rect_area(4, 5))

# 2. Wildcard import
from graphics.circle import *
print("Circle area:", area(3))

# 3. Import a module with an alias
import graphics.threed_graphics.cuboid as cuboid
print("Cuboid volume:", cuboid.volume(2, 3, 4))

# Additional demonstration of the sphere module
from graphics.threed_graphics import sphere
print("Sphere volume:", sphere.volume(3))
