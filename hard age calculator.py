# Age Calculator
day_of_birth =  int(input("Your day of birth: "))
month_of_birth = int(input ("Your month of birth: "))
year_of_birth = int(input("Your year of birth: "))
# Current information 
Current_day  = int(input("Current day:"))
Current_month = int(input("Current month: "))
Current_year = int(input("Current year: "))
# Calculation
Age_in_years = Current_year - year_of_birth
Age_in_months = Age_in_years and Current_month - month_of_birth
Age_in_days = Age_in_years and Age_in_months and Current_day - day_of_birth
print(Age_in_years)
print(Age_in_months)
print(Age_in_days)
# Total days alive 
Total_days_alive = (Current_day - day_of_birth) + (Current_month - month_of_birth) + (Current_year - year_of_birth)
print(Total_days_alive)
# Calculation
age_in_years = Current_year - year_of_birth
if month_of_birth > Current_month: 
   age_in_years =(Current_year - 1) - year_of_birth
print(age_in_years)
age_in_months = Current_month - month_of_birth
if age_in_months <= 0:
   age_in_months = (Current_month + 12) - month_of_birth 
print(f"{age_in_years} years and {age_in_months} months")
age_in_days = Current_day - day_of_birth
#  if Birthday has not occured yet
months = [31,28,31,30,31,30,31,31,30,31,30,31]
if age_in_days <= 0:
   if month_of_birth == 2 and ((Current_year % 4 == 0 and Current_year % 100 != 0) or Current_year % 400 == 0):
      feb = 29
      in_days = (Current_day + feb) - day_of_birth 
      print(f"{age_in_years}years, {age_in_months} months and {in_days} days.")
   else:
      a_i_d = (Current_day + months[Current_month-1]) - day_of_birth 
      print(f"{age_in_years}years, {age_in_months} months and {age_in_days} days.")
# leap year





   