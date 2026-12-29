#write a program to accept three paper marks and calculate total marks, percentage and display and check if percentage is greater than equal to 65 and gender is male so he is eligible else not eligible
marks1 = float(input("Enter marks for paper 1: "))
marks2 = float(input("Enter marks for paper 2: "))
marks3 = float(input("Enter marks for paper 3: "))
total = marks1 + marks2 + marks3
percentage = (total / 300) * 100
gender = input("Enter gender (male/female): ")
if percentage >= 65 and gender == "male":
    print("The candidate is eligible.")
else:
    print("The candidate is not eligible.")