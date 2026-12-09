memory = None

while True:
    if memory is None:
        first_input = input("Enter first number (or type 'quit'): ")
        if first_input.lower() == 'quit':
            break
        first_number = float(first_input)
    else:
        first_number = memory

    Operator = input("Enter the operator (+, -, *, /, //, %, **) or type 'quit': ")
    if Operator.lower() == 'quit':
        break

    second_input = input("Enter the second number (or type 'quit'): ")
    if second_input.lower() == 'quit':
        break
    second_number = float(second_input)

    result = None
    if Operator == "+":
        result = first_number + second_number
    elif Operator == "-":
        result = first_number - second_number
    elif Operator == "*":
        result = first_number * second_number
    elif Operator == "/":
        result = first_number / second_number
    elif Operator == "//":
        result = first_number // second_number
    elif Operator == "%":
        result = first_number % second_number
    elif Operator == "**":
        result = first_number ** second_number
    else:
        print("Invalid Operator!")
        continue

    print(f"Result: {result}")

    choice = input(f"Continue with {result}? (y/n/quit): ").lower()
    if choice == 'quit':
        break
    elif choice == 'y':
        memory = result
    else:
        memory = None