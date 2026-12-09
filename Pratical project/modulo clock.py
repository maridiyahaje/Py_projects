total_seconds = int(input("Enter the total_seconds: "))

hour = total_seconds // 3600
minute = (total_seconds % 3600) // 60
second = total_seconds % 60

print(hour)
print(minute)
print(second)

if hour == 1:
    print("hour")
else:
    print("hours") 
if minute == 1:
    print("minute") 
else:
    print("minutes")
if second == 1:
    print("second") 
else:
    print("seconds")              

#print(f"{total_seconds} seconds is {hour}hour, {minute}minute and {second}second.
# """"
""""
def solution(name, cohort):
 Name: {\n name}
Cohort: {\n cohort}
Status: Ready 
return f""Name: Ada\nCohort:  \nStatus: Ready""
pass



def solution(name, cohort):
 return f""Name: {name}\nCohort:{cohort}\nStatus: Ready"

 pass


def solution(name, a, b, c):
    digits = [a, b, c]
    add = sum(digits)
    average = sum / len(digits)
    ave = round(average, 2)
    maximum = max(digits)
    return f"Student: {name}\nSum: {add}\nAverage: {ave}\nMaximum: {maximum}"
    pass

Student: <name>
Sum: <sum>
Average: <average>
Maximum: <maximum>
"""