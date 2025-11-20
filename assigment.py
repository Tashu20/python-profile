#name : tashu goyal
# roll no : 
#course : BCA(Ai & DS)
# sem : 1st
#subject : problem solving with python
#assignment no : Unit-1 MIni Project-1
# title : student profile console application
# date : 14/11/2025
# ----------------------------------------------------------------------
# student_profile system
#----------------------------------------------------------------------
print("welcome to student profile console application")
#----task 2: input & variables----
full_name = input("Enter your full name: ")
roll_number = input("Enter your roll number: ")
program = input("Enter your program (e.g., BCA, BSc): ")
university = input("Enter your university name: ")
city = input("Enter your city: ")
age = input("Enter your age: ")
hobbies = input("Enter your hobbies (comma-separated): ")
#----task 3: Operators and demonstration----
print("\n--- Let's practice some python operators ---")
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))
print("/n Arithmetic Operators:")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a / b = {a / b}")
print(f"a % b = {a % b}")
print(f"a // b = {a // b}")
print(f"a ** b = {a ** b}")
print("\n Assignment Operators:")
X = a
X += b
print(f"X += b: {X}")
X -= b
print(f"X -= b: {X}")
print("\n Comparison Operators:")
print(f"a == b: {a == b}")
print(f"a != b: {a != b}")
print(f"a > b: {a > b}")
print(f"a < b: {a < b}")
print(f"a >= b: {a >= b}")
print(f"a <= b: {a <= b}")
print("\n Logical Operators:")
print(f"(a > 0) and (b > 0): {(a > 0) and (b > 0)}")
print(f"(a > 0) or (b > 0): {(a > 0) or (b > 0)}")
print(f"not(a > 0): {not(a > 0)}")
print("\n Identity Operators:")
print(f"a is b: {a is b}")
print(f"a is not b: {a is not b}")
print("\n Membership Operators:")
name_check = "a"  # Example character to check
print(f"'a' in full_name: {'a' in full_name}")
print(f"'z' not in full_name: {'z' not in full_name}")
#----task 4: String operations----
print("\n--- String Operations on Formatting ---")
print("original full name:", full_name)
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())
print("Title Case:", full_name.title())
print("character count (including spaces):", len(full_name))
print("replaced spaces with underscores:", full_name.replace(" ", "_"))
print(f"\n\Escape characters:nNew Line:\n\tWelcome{full_name}\n\tlet's learn\"python\"programming together!")

#----task 5: Final profile Output ----
print("\n---------------")
print("\tSTUDENT PROFILE SYSTEM")
print("---------------")
print(f"Full Name     : {full_name}")
print(f"Roll Number   : {roll_number}")
print(f"Program       : {program}")
print(f"University    : {university}")
print(f"City          : {city}")
print(f"Age           : {age}")
print(f"Hobbies       : {hobbies}")
print("---------------")
print("Welcome to python programming!")
# -----task 6: Bonus task-----
save = input("Do you want to save your profile to a file? (yes/no): ")
if save.lower() == "yes":
    with open("student_profile.txt", "w") as file:
        file.write("---------------\n")
        file.write("\tSTUDENT PROFILE SYSTEM\n")
        file.write("---------------\n")
        file.write(f"Full Name     : {full_name}\n")
        file.write(f"Roll Number   : {roll_number}\n")
        file.write(f"Program       : {program}\n")
        file.write(f"University    : {university}\n")
        file.write(f"City          : {city}\n")
        file.write(f"Age           : {age}\n")
        file.write(f"Hobbies       : {hobbies}\n")
        file.write("---------------\n")
        file.write("Welcome to python programming!\n")
    print("Profile saved to student_profile.txt")
else:
    print("Profile not saved.")