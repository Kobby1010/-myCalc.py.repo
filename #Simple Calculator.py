#Simple Calculator

def add(x, y):
    return x + y 

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by Zero"
    
print("Select Operation:")
print("1. add")
print("2. subtract")
print("3. multiply")
print("4. Divide")

while True:
    choice = input("Enter choice(1/2/3/4): ")

    if choice in ('1','2','3','4'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        except ValueError:
            print("invalid input. Please enter numbers only.")
            continue

        if choice == '1':
            print(f"Result:{add(num1, num2)}")

        elif choice == '2':
            print(f"Result:{subtract(num1, num2)}")

        elif choice == '3':
            print(f"Result:{multiply(num1, num2)}")

        elif choice == '4':
            print(f"Result:{divide(num1, num2)}")


    else:
        print("Invalid choice")

    next_calc = input("Do you want to perform another calculation? (yes, no): ")

    if next_calc.lower() != 'yes':
        break    

        




    