is_on = True

# Display Menu

while is_on:
    
    print("\nAvailable Operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Exponentiation (^)")
    print("7. Exit")
    
    choice = int(input("Pick an option to proceed: "))
    
    match choice:
        
        case 1:
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(f"The sum is {a + b}")
        
        case 2:
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(f"The difference is {a - b}")
        
        case 3:
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(f"The product is {a * b}")
            
        case 4:
            a = int(input("Enter the divisor: "))
            b = int(input("Enter divident: "))
            print(f"The result of the division is {a / b}")
            
        case 5:
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(f"{a} mod {b} is {a % b}")
        
        case 6:
            a = int(input("Enter the base number: "))
            b = int(input("Enter the exponent number: "))
            print(f"The exponential of  is {a ** b}")
        
        case 7:
            print("Goodbye")
            is_on = False
            
        case _:
            print("Invalid option")
    
        
        
        