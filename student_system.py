
print("===============================================")
print("Welcome to Smart Student Life Management System")
print("================================================")

student_name = input("enter your name: ")
student_ID = input("enter your student ID: ")
daily_study_hours = float(input("how long do you study in one day: "))
monthly_pocket_money = int(input("how much is your monthly budget: "))

total_expenses = 0
final_grade = "Not calculated yet"
attendance_percentage = 0.0

#step-3: Main menu System

while True:
    print("\n========Main Menu========")
    print("1.Class Attendance Tracker")
    print("2.Study Session Manager")
    print("3.Exam Result Tracker")
    print("4.Monthly Expense Tracker")
    print("5.Daily problem Solver")
    print("6.Exit")
    
    choice = input("please select the option from main menu(1/2/3/4/5/6): ")
    
    #step-4: Class attendance Tracker   
    
    if choice == "1":
        total_classes = int(input("enter the total class has been completed: "))
        attended_classes = int(input("enter the number of classes you attended: "))
        attendance_percentage = (attended_classes / total_classes * 100)
        print(f"Attended percentage: {attendance_percentage}%")
        if attendance_percentage >= 75:
            print("Eligible for Exam")
        else:
            print("Not eligible")
            
    #step-5: Study Session Manager
    
    elif choice == "2":
        subject_name = input("enter the subject Name: ")
        study_sessions = int(input("enter the number of study sessions: "))
        for i in range(1, study_sessions + 1):
            print(f"study session {i} completed")
        
        completion_confirmation = input("did you complete all session-yes/no: ")
        if completion_confirmation.strip().lower() == "yes":
            print("Great consistency")
        else:
            print("Try to improve tomorrow")
            
    #step-6: Exam result checker
    
    elif choice == "3":
        python_marks = int(input("enter your python marks: "))
        math_marks = int(input("enter the math marks: "))
        english_marks = int(input("enter the English marks: "))
        total_marks = python_marks + math_marks + english_marks
        average_marks = round(total_marks / 3)
        
        if average_marks >= 80:
            final_grade = "A"
        elif average_marks >= 70:
            final_grade = "B"
        elif average_marks >= 60:
            final_grade = "C"
        else:
            final_grade = "F"
        
        print(f"Total marks = {total_marks}, Average Marks = {average_marks}, Grade = {final_grade}")
        
    #step-7: Monthly Expense Tracker
    
    elif choice == '4':
        food_expense = int(input("enter monthly food expenses: "))
        internet_expense = int(input("enter monthly internet expenses: "))
        transport_expense = int(input("enter monthly transport expenses: "))
        other_expense = int(input("enter monthly other expenses: "))
        total_expenses = food_expense + internet_expense + transport_expense + other_expense
        print(f"Total expenses: {total_expenses}")
        
#step-8: Daily problem Solver

    elif choice == '5':
        while True:
            print(" ========Sub Menu========")
            print("1.Even or odd checker")
            print("2.Largest Number finder")
            print("3.Simple Sum Calculator")
            print("4.Back to Main Menu")
            option = input("Select option (1/2/3/4): ")
            
            if option == '1':
                n = int(input("Enter a number: "))
                if n % 2 == 0:
                    print(" Number is even")
                else:
                    print("Number is odd")
                    
            elif option == '2':
                x = float(input("Enter the first number: "))
                largest = x
                for i in range(2):
                    m = float(input(f"Enter {i+2}th number: "))
                    if m > largest:
                        largest = m
                print("The largest number is:", largest)
            elif option == '3':
                total = 0
                for i in range(2):
                    num = float(input(f"Enter {i+1}th number: "))
                    total += num
                print("Summation:", total)
            elif option == '4':
                print("Going back to Main Menu...")
                break  
            else:
                print("Invalid option! Please try again.")

    elif choice == "6":
        print("Exiting the system...")
        break
    else:
        print("Invalid choice! Please select a valid option between 1 and 6.")
#step-9: countdown Timer(while loop practice)


print("  Session closing in...")
count = 5
while count >= 1:
    print(count)
    count -= 1

print("  ***Session Finished successfully***"  )

# Final Summary
print("============= FINAL SUMMARY ==========")
print(f"Student Name      : {student_name}")
print(f"Student ID        : {student_ID}")
print(f"Attendance        : {attendance_percentage}%")
print(f"Last Grade        : {final_grade}")
print(f"Monthly Expenses  : {total_expenses}")
remaining_pocket_money = monthly_pocket_money - total_expenses
print(f"Remaining Balance : {remaining_pocket_money}")
print("======================================")
print("Thank you for using the system")
   