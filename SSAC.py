# Simple Shape Area Calculator
# This program calculates the area of different shapes

import math

# Function to calculate the area of a rectangle
def calculate_rectangle_area(width, height):
    # Multiply width by height to get the area
    return width * height

# Function to calculate the area of a circle
def calculate_circle_area(radius):
    # Use the formula: π * r²
    return math.pi * radius ** 2

# Function to calculate the area of a triangle
def calculate_triangle_area(base, height):
    # Use the formula: (base * height) / 2
    return (base * height) / 2

# Main program starts here
print("=== Shape Area Calculator ===")

# Get rectangle dimensions from the user
rect_width = float(input("Enter rectangle width: "))
rect_height = float(input("Enter rectangle height: "))
# Call the rectangle function and display the result
rect_area = calculate_rectangle_area(rect_width, rect_height)
print(f"Rectangle area: {rect_area}\n")

# Get circle radius from the user
circle_radius = float(input("Enter circle radius: "))
# Call the circle function and display the result
circle_area = calculate_circle_area(circle_radius)
print(f"Circle area: {circle_area:.2f}\n")

# Get triangle dimensions from the user
tri_base = float(input("Enter triangle base: "))
tri_height = float(input("Enter triangle height: "))
# Call the triangle function and display the result
tri_area = calculate_triangle_area(tri_base, tri_height)
print(f"Triangle area: {tri_area}")

input('Press ENTER to exit')