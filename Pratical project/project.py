""""
print("=================================")
print("     STUDENT RESULT                ")
print("=================================\n")

student_name = input("Enter your name: ")
print(student_name)

mathematics_score = int(input("Enter your mathematics score: "))
english_score = int(input("Enter your english score: "))
python_score = int(input("Enter your python score: "))
go_score = int(input("Enter your go score: "))

total_score = mathematics_score + english_score + python_score + go_score
print(total_score)
average = total_score // 4
print(average)
"""
"""
start = int(input("Start: "))
end = int(input("End: "))

for number in range(start, end + 1 ):
    print(number)
"""
"""
print(f"{"=" * 5}"
     "ATM"
     f"{"=" * 5}"
     "1.Check balance"
     "2.Deposit"
     "3.Withdraw"
     "End"
      )
balance = 50,000
user_choice = input("Enter your choice: ")
if user_choice == "1":
    print("Your balance is {balance}")
elif user_choice == "3":
    withdraw_amount = int(input("Enter amount: "))
    balance -= withdraw_amount
    print("Withdraw Successful\n"
          f"Your balance is {balance}"
    )
elif user_choice == "2":
    deposit = int(input("Enter deposit: "))
    balance  += deposit 
""
"""UNDERSTANDING DATA
1. String
2.integer
3. integer
Dictionary
dictionary is the most suitable to be used because it makes it clearer by assigning the key to their appropriate Value
name = input("Enter your name: ")
age = int(input("Enter your age: "))
score = int(input("Enter your score: "))
print(name)
print(age)
print(score)

STRING & LIST
text[0] = "P" 
text[-1] = "n"
text[:6] = "Python"
text.upper() = "PYTHON IS EASY TO LEARN"
text.lower() = "python is easy to learn"
text.split() = ["Python", "is","easy", "to", "learn"]

split is used in separating the value it is being to.

ALGORITHM
1. Ask the user to enter a sentence
2.remove the uncessary space from the beginning to the end by using .strip()
3. use the built-in function .lower() to convert it to lowercase
4.use the built-in function .split() to separate the words it.
5. print the inputed things

input : the sentence that was provided
process : the of removing the uncessary spaces . conversion to lowecaser and splitting them
output : printing the information that has been giving

user_sentence = input("Enter a sentence: ")
cleaned_sentence = user_sentence.strip
lower_case_sentence = cleaned_sentence.lower()
sentence = lower_case_sentence.split()
print(user_sentence)
QUESTION 3
1. list
2.tuple
3.set

"""
"""""
students = [] # list of [name, score]

while True:
    print("\n1. Add 2. Remove 3. Display 4. Sort 5. Search 6. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Enter name: ")
        score = int(input("Enter score: "))
        students.append([name, score])

    elif choice == "2":
        name = input("Enter name to remove: ")
        for s in students:
            if s[0] == name:
                students.remove(s)
                break

    elif choice == "3":
        for s in students:
            print(s[0], s[1])

    elif choice == "4":
        students.sort() # sorts by name
        print("Sorted")

    elif choice == "5":
        name = input("Enter name to search: ")
        found = False
        for s in students:
            if s[0] == name:
                print(s[0], s[1])
                found = True
        if not found:
            print("Not found")

    elif choice == "6":
        break
    """
#nums = input("Enter numbers: ").split()
#unique = list(set(nums))
#unique.sort(int)
for n in unique:
   # print(n)

integer = [1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10]
integer = int(input("Enter any integer: "))
for int in integer:
    print(integer)

