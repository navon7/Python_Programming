# Week 1: Introduction to Python
# A simple script to calculate the area of a circle

import math

def calculate_area(radius):
    """Calculates the area of a circle given its radius."""
    return math.pi * (radius ** 2)

def main():
    print("Welcome to Python Programming!")
    
    # Get user input
    try:
        radius = float(input("Enter the radius of the circle: "))
        area = calculate_area(radius)
        print(f"The area of a circle with radius {radius} is: {area:.2f}")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
