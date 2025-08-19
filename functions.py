from datetime import datetime

current_date = datetime.now().year
DOB = int(input("please enter your Year of Birth: "))
age = current_date - DOB
print(f"your age is {age}")
if age >= 18:
    print("congratulations! you are old enough to vote")
elif 18 > age >= 0:
    x = 18 - age
    print(f'wait for {x} more years to vote')