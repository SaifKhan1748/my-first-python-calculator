try:
    a=int(input("Enter the First Number: "))
    b=int(input("Enter the Second Number: "))

    print("Select the operation you want to perform:\n+ for Addition\n- for Subtraction\n* for Multiplication\n/for Division")
    o=input("Enter the operation:")
    match o:
        case '+':
            print(f"The Addition of {a} and {b} is {a+b}")
        case '-':
            print(f"The Subtraction of {a} and {b} is {a-b}")
        case '*':
            print(f"The Multiplication of {a} and {b} is {a*b}")
        case '/':
            print(f"The Division of {a} and {b} is {a/b}")
        case default:
            print("Invalid operation")

except exception as e:
    print("Enter The valid input")

   