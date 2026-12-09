import datetime

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters:  "))
height_in_meters = height
height_in_centimeter = height * 100

print("Choose your height unit:")
print("1 = Meters ")
print("2 = Centimeters ")
print("3 = Feet and Inches ")
choice = input("Enter 1, 2, or 3: ")


total_inches = (height * 100) / 2.54 
feet = int(total_inches // 12) 
inches = round(total_inches % 12, 1)
if choice == "1":
    height = float(input("Enter height in meters: "))
elif choice == "2":
    cm = float(input("Enter height in centimeters: "))
    height = cm / 100
else:
    ft_in = float(input("Enter height in foot.inches (e.g., 5.10): "))
    foot = int(ft_in)
    inches = round((ft_in - foot) * 10, 1) # Extracts the decimal part as inches
    total_inches = (foot * 12) + inches
    height = (total_inches * 2.54) / 100


height_in_inches_and_foot = (f" ft {inches} in")
print("Height in meters:")
print(height_in_meters)
print("Height in centimeters:")
print(height_in_centimeter)
print("Height in feet and inches:")
print(height_in_inches_and_foot)

BMI = weight / (height_in_meters ** 2)
print("Your BMI is:")
print(round(BMI, 1))
if BMI < 18.5:
    category = "Underweight"
elif BMI > 24.9:
    category = "Overweight"
else:
    category = "Normal"
print("Category")
print(category)


###elif height == height_in_centimeter :
  ####
   