# Student Grading System
# Student_name and Roll_no

Student_name = input("Enter a Student_name: ")
Roll_no = input("Enter a Roll_no: ")

#Marks
marks = []  # list to store all subject marks

for i in range(1, 6):
    while True:  # repeat until valid mark entered
        try:
            mark = float(input(f"Subject {i}: "))
            if 0 <= mark <= 100:
                marks.append(mark)  # append to the list
                break
            else:
                print(" Invalid Marks - Kindly enter a value between 0 and 100.")
        except ValueError:
            print("Kindly enter a number (0–100).")


#Total marks
Total = sum(marks)
Average = Total/5
Percentage = Total/500 * 100

# Step 4: Grade calculation
if Percentage >= 90:
    grade = "A"
elif Percentage >= 80:
    grade = "B"
elif Percentage >= 70:
    grade = "C"
elif Percentage >= 60:
    grade = "D"
elif Percentage >= 50:
    grade = "E"
elif Percentage >= 40:
    grade = "F"
else:
    grade = "Fail"

#Display Student Report
print("==============")
print("==Student Report==")
print("==============")
print(f" Name: {Student_name}")
print(f" Roll_no: {Roll_no}")
print(f"Total Marks: {Total}/500")
print(f"Average Marks: {Average:.2f}")
print(f"Percentage: {Percentage:.2f}%")
print(f"grade: {grade}")

#messege
if grade == "fail":
    print("Better luck next time, Study well")
else:
    print("Pass: Congratulations you passed successfully")


