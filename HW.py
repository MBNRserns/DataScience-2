import numpy as np

def linear_equation(a, b, x):
    return a * x + b

def quadratic_equation(a, b, c, x):
    return a * x**2 + b * x + c

def main():
    print("Choose the type of equation:")
    print("1. Linear (y = ax + b)")
    print("2. Quadratic (y = ax^2 + bx + c)")
    
    choice = input("Enter 1 for Linear or 2 for Quadratic: ")

    if choice == "1":
        print("\nYou chose a Linear equation.")
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))

        print("\nOutput values for y = {}x + {} from x = 0 to 10:".format(a, b))
        for x in range(11):
            y = linear_equation(a, b, x)
            print(f"x = {x}, y = {y}")

    elif choice == "2":
        print("\nYou chose a Quadratic equation.")
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        c = float(input("Enter coefficient c: "))

        print("\nOutput values for y = {}x² + {}x + {} from x = 0 to 10:".format(a, b, c))
        for x in range(11):
            y = quadratic_equation(a, b, c, x)
            print(f"x = {x}, y = {y}")

    else:
        print("Invalid choice. Please run the program again and choose 1 or 2.")

# Run the program
main()