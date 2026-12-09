print("=================================")
print("     MAZ_MART                 ")
print("=================================\n")
print(f"1. Sign up \n2. Login \n3. Exit")
option =input("Enter your option: ")
if option == "1":
        print("Sign up")
elif option == "2":
        print("Login")
else:
        print("Exit") 
while True:
    if option == "1":
        user_name = input("Enter your name:")
        if user_name == user_name.isalpha():
            print(user_name)
        else: 
          print(f"Invalid User_name.\n Plese insert correct User_name.\n Only alphabet is allowed.")
        break
    Email = input("Enter your email: ").isalpha() .isdigit()
    print(Email)
""""
name = "Aisha"
def greet(name):
    print(f"Hello {name}")
greet(name)
"""
""""
def add(a, b):
    sum = a + b 
    result = sum
    return result
print(add(15, 25))  

def greet():
 print("Welcome to Python")
greet()
"""

    
    

        
def student_info(name, course="Python"):
    print(name, course)
student_info("Ali")
student_info("Aisha", "Cybersecurity") 


def check_score(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"

print(check_score(40))
print(check_score(75))    

def calculate_total(numbers):

    total = 0

    for number in numbers:
         total = total + number

    return total   


def calculate_sum(numbers):
     total = 0 

     for number in numbers:
          total = total + number 
     return total 

scores = [15, 25, 35, 45]     



def student_info(name , course = "Python"):
     print(name, course)

student_info("Ali")
student_info("Aisha, Cybersecurity")


def check_score(score):
     if score >= 50:
        return "Pass"
     else:
          return "Fail"
     
check_score(40)
check_score(75)
print(check_score)


def calculate_total(numbers):
     total = 0

     for number in numbers:
          total = total + number
          return total
     scores = [12, 18, 20, 30]
     print(scores)


name = "Ali"
def change_name(name):
    name  = "Aisha"

print(name)
change_name()
print