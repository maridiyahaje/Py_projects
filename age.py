age = int(input("Enter the age: "))
if age >= 18:
    print("Access granted. Welcome!")
else:
    years_needed = 18 - age 
    print(f"Acces denied. You need {years_needed} more years.")