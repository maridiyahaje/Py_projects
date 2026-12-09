'''
def get_marital_info(first_name, last_name, marital_status):
    pass
def get_year(current_year, age):
    return get_year, get_marital_info
    pass

First_name = input("Enter your first name: ")
Last_name = input("Enter your last name: ")
Marital_status = input("Enter your marital_status: ")
if Marital_status == "Single":
                else:
    Marital_status = str("Married")    
date_of_birth = input("Enter your date of birth: ")
Age = input("Enter your age: ")
print(f"My first name {First_name} is.\n My last name {Last_name} is .\n I have been married for {Marital_status} years . \nMy age is {Age}  ")
'''

def checking_profile(cy, by):
        First_name = input("Enter your first name: ")
        Last_name = input("Enter your last name: ")
        Marital_status = input("Enter your marital_status: ")

        return f"My first name {First_name} is.\nMy last name {Last_name} is.\nI am {Marital_status} .\nMy age is {current_year - birth_year}  "

current_year = 2026
birth_year = int(input("What year were you born? "))
print(checking_profile(current_year, birth_year))