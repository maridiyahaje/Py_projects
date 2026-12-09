"""""
import datetime
weight = float(input("Enter your weight in kg: "))

# 1. Ask the user which unit they want to use for height
print("Choose your height unit:")
print("1 = Meters (e.g., 1.75)")
print("2 = Centimeters (e.g., 175)")
print("3 = Feet and Inches (e.g., 5.10 for 5ft 10in)")
choice = input("Enter 1, 2, or 3: ")

# 2. Process height based on their single choice
if choice == "1":
    height = float(input("Enter height in meters: "))
elif choice == "2":
    cm = float(input("Enter height in centimeters: "))
    height = cm / 100
else:
    ft_in = float(input("Enter height in feet.inches (e.g., 5.10): "))
    feet = int(ft_in)
    inches = round((ft_in - feet) * 10, 1) # Extracts the decimal part as inches
    total_inches = (feet * 12) + inches
    height = (total_inches * 2.54) / 100

# 3. Calculate BMI
BMI = round(weight / (height ** 2), 1)
print("Your BMI is:")
print(BMI)

# 4. Determine Category
if BMI < 18.5:
    category = "Underweight"
elif BMI > 24.9:
    category = "Overweight"
else:
    category = "Normal"

print("Category:")
print(category)

# 5. Calculate Ideal Weight Range
min_ideal = round(18.5 * (height ** 2), 1)
max_ideal = round(24.9 * (height ** 2), 1)

print("Ideal weight range:")
print(f"{min_ideal} kg to {max_ideal} kg")

# 6. Save to File
save_choice = input("Would you like to save this data? (y/n): ")

if save_choice == "y":
    current_date = datetime.date.today()
    with open("bmi_history.txt", "a") as file:
        file.write(f"{current_date}, Weight: {weight}, Height: {round(height, 2)}m, BMI: {BMI}, Category: {category}\n")
    print("Saved successfully!")
    """

"""
numbers = [10, 3, 7, 2, 15, 6]
even = [2, 6, 10]
if number in numbers == even:
    print(numbers)

r=1
t=2

def i():
"""
for i in range(5):
    if i == 3:
        break
    print(i)