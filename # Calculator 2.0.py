# Calculator 2.0 upgrade

import math

def calculator():
    while True:
        print("\n===Calculator 2.0===")
        print("1. Addition(+)")
        print("2. Subtraction(-)")
        print("3. Multiplication(*)")
        print("4. Division(/)")
        print("5. Square(x^2)")
        print("6. Square root (sqrt(x))")
        print("7. Power(x^y)")
        print("8. Exit")

        choice = input("Choose an option (1-8): ")

        try:
            if choice in ['1','2','3','4','5','6','7']:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print(f"Result: {num1 + num2}")
                
                elif choice == '2':
                    print(f"Result: {num1 - num2}")

                elif choice == '3':
                    print(f"Result: {num1 * num2}")

                elif choice == '4':
                    if num2 != 0:
                        print(f"Result: {num1 / num2}")
                    else:
                        print("Error: Division by zero!")
                    
                
                elif choice == '5':
                    print(f"Result: {num1 ^ num2}")




