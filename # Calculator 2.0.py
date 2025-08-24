# Calculator 2.0 upgrade

import math

def calculator():
    history = []
    while True:
        print("\n===Calculator 2.0===")
        print("1. Addition(+)")
        print("2. Subtraction(-)")
        print("3. Multiplication(*)")
        print("4. Division(/)")
        print("5. Square(x^2)")
        print("6. Square root (sqrt(x))")
        print("7. Power(x^y)")
        print("8. Logarithm(log10)")
        print("9. Sine (sinx)")
        print("10. Cosine (cosx)")
        print("11. Tangent(tanx)")
        print("12. Show history")
        print("13. Exit")

        choice = input("Choose an option (1-13): ")

        try:
                if choice == '1':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    print(f"Result: {num1 + num2}")
                
                elif choice == '2':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    print(f"Result: {num1 - num2}")

                elif choice == '3':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    print(f"Result: {num1 * num2}")

                elif choice == '4':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    if num2 != 0:
                        print(f"Result: {num1 / num2}")
                    else:
                        print("Error: Division by zero!")

                elif choice == '5':
                    num = float(input("Enter number: "))
                    print(f"Result: {num **2}")

                elif choice == '6':
                    num = float(input("Enter number: "))
                    if num >= 0:
                        print(f"Result: {math.sqrt(num)}")
                    else:
                        print("Error: Cannot find square root of a negative number!")

                elif choice == '7':
                    num1 = float(input("Enter the base number: "))
                    num2 = float(input("Enter the exponent: "))
                    print(f"Result: {num1 ** num2}") 

                elif choice == '8':
                    num = float(input("Enter a number: "))
                    if num > 0:
                        print(f"Result: {math.log10(num)}")
                        history.append(f"{math.log10(num)}")

                elif choice == '9':
                    angle = float(input("Enter angle in degrees: "))
                    print(f"Result: {math.sin(math.radians(angle))}")
                    history.append({math.sin(math.radians(angle))}) 

                elif choice == '10':
                    angle = float(input("Enter angle in degrees: "))
                    print(f"Result: {math.cos(math.radians(angle))}")
                    history.append({math.cos(math.radians(angle))}) 

                elif choice == '11':
                    angle = float(input("Enter angle in degrees: "))
                    print(f"Result: {math.tan(math.radians(angle))}")
                    history.append({math.tan(math.radians(angle))}) 

                elif choice == '12':
                    if history:
                        print("\n=== Calculation History ===")
                        for item in history:
                            print(item)
                    else:
                            print("No history yet")

                elif choice == '13':
                    print("Goodbye")   
                    break

                else:
                    print("Invalid choice. Try again.")

        except ValueError:
            print("Error. Please Enter a valid number.")
    

calculator()

                    





