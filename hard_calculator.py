'''
The Memory Calculator 🧠

Create a calculator that:

1. Asks the user for two numbers
2. Asks for an operator (+, -, *, /, //, %, **)
3. Performs the calculation
4. Stores the result in a "memory"
5. Asks: "Continue with this result? (y/n)"
6. If 'y', use the result as the first number for the next operation
7. If 'n', start fresh with new numbers
8. Type 'quit' at any time to exit

Example Flow:

```
Enter first number: 10
Enter operator: +
Enter second number: 5
Result: 15
Continue with 15? (y/n): y
Enter operator: *
Enter second number: 2
Result: 30
Continue with 30? (y/n): n
Enter first number: 100
Enter operator: /
Enter second number: 4
Result: 25.0
```

Concepts Tested:

· Variables & reassignment
· Type conversion (float())
· Comparison operators
· Logical operators (checking 'y' or 'n')
· While loops (implicitly - you'll need to keep running)
· String formatting
· input() handling edge cases
🟡 Mid Level (2 Questions)

'''
first_number = int(input("Enter first number: "))
Operator = input("Enter the operator: ")
second_number = int(input("Enter the second number: "))

 if Operator == "+":
            Addition = first_number + second_number
            print(Addition)
    elif Operator == "-":
            Subtraction = first_number - second_number
            print(Subtraction)
    elif Operator == "*":
            Multiplication = first_number * second_number
            print(Multiplication)
    elif Operator == "/":
            Division = first_number / second_number
            print(Division)
    elif Operator == "//":
            Double_division = first_number // second_number
            print(Double_division)
    elif Operator == "%":
            Modulo = first_number % second_number
            print(Modulo)
    elif Operator == "**":
            Exponential = first_number ** second_number
            print(Exponential)
    else:
            print("Invalid Operator!")
   # while True:
      #  print("do you want to continue with memory")
      ##    first_number = Addition
        #    second_number = int(input("enter second number: "))
         #   mem_res = first_number + second_number
         #   print("the mem res is", mem_res)

        #else:
         #      first_number = int(input("enter first number: "))
          #     second_number_number = int(input("enter second number: "))
           ##   print("the res is ", Addition)

result = int(first_number")
print(f"Result: {result}")
choice = input(f"Continue with{result}?(y/n): ")
if choice != 'y':
    start_fresh = input("Enter the first number: ")
    result  = float(start_fresh) 
#brea
#memory = None
        # Asks = input(f"Continue with this {Addition}result? (y/n): ")    
        # print(Asks)







