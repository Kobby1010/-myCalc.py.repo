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
                    result = num1 + num2
                    print(f"Result: {result}")
                    history.append(f"{num1} + {num2} = {result}")
                
                elif choice == '2':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    result = num1 - num2
                    print(f"Result: {result}")
                    history.append(f"{num1} - {num2} = {result}")

                elif choice == '3':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    result = num1 * num2
                    print(f"Result: {result}")
                    history.append(f"{num1} * {num2} = {result}")

                elif choice == '4':
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    if num2 != 0:
                        result = num1 / num2
                        print(f"Result: {result}")
                        history.append(f"{num1} / {num2} = {result}")

                    else:
                        print("Error: Division by zero!")

                elif choice == '5':
                    num = float(input("Enter number: "))
                    result = num **2
                    print(f"Result: {result}")
                    history.append(f"{num} ^2 = {result}")

                elif choice == '6':
                    num = float(input("Enter number: "))
                    if num >= 0:
                        result = math.sqrt(num)
                        print(f"Result: {result}")
                        history.append(f"√{num} = {result}")
                    else:
                        print("Error: Cannot find square root of a negative number!")

                elif choice == '7':
                    num1 = float(input("Enter the base number: "))
                    num2 = float(input("Enter the exponent: "))
                    result = num1 ** num2
                    print(f"Result: {result}") 
                    history.append(f"{num1} ^ {num2} = {result}")

                elif choice == '8':
                    num = float(input("Enter a number: "))
                    if num > 0:
                        result = math.log10(num)
                        print(f"Result: {result}")
                        history.append(f"log10({num}) = {result}")
                    else:
                        print("Error: Logarithm only works for positive numbers!")

                elif choice == '9':
                    angle = float(input("Enter angle in degrees: "))
                    result = math.sin(math.radians(angle))
                    print(f"Result: {result}")
                    history.append(f"sin({angle}°) = {result}") 

                elif choice == '10':
                    angle = float(input("Enter angle in degrees: "))
                    result = math.cos(math.radians(angle))
                    print(f"Result: {result}")
                    history.append(f"cos({angle}°) = {result}") 

                elif choice == '11':
                    angle = float(input("Enter angle in degrees: "))
                    result = math.tan(math.radians(angle))
                    print(f"Result: {result}")
                    history.append(f"tan({angle}°) = {result}") 

                elif choice == '12':
                    if history:
                        print("\n=== Calculation History ===")
                        for item in history:
                            print(item)
                    else:
                            print("No history yet")

                elif choice == '13':
                    print("Goodbye 👋🏼")   
                    break

                else:
                    print("Invalid choice. Try again.")

        except ValueError:
            print("Error. Please Enter a valid number.")
    

calculator()

                    





