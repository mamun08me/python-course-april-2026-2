#Testing
print("Welcome to Smart Student Life Management System")
student_name=input("enter your name: ")
student_ID=input("enter your student ID: ")
daily_study_hours= float(input("how long do you study in one day: "))
monthly_pocket_money= int(input(" how much is your monthy budget: "))

#step-3: Main menu System
while True:
    print("========Main Menu========")
    print("1.Class Attendance Tracker")
    print("2.Study Session Manager")
    print("3.Exam Result Tracker")
    print("4.Monthly Expense Tracker")
    print("5.Daily problem Solver")
    print("6.Exit")
    
#step-4: Class attendance Tracker
    choice=input("please select the option from main menu(1/2/3/4/5/6): ")
    if choice=="1":
        total_classes=int(input("enter the total class has been compeleted: "))
        attended_classes=int(input("enter the number of classes you attended: "))
        attended_parcentage=(attended_classes/total_classes*100)
        print(f"attended_percentage")
        if attended_parcentage>=75:
            print("Eligible for Exam")
        else:
            print("Not eligible")
#step-5: Study Session Manager
    elif choice=="2":
        subject_name=input("enter the subject Name: ")
        study_sessions=int(input("enter the number of study sessions: "))
        for i in range(1,study_sessions+1):
            print(f"study session {i} completed")
            
        completion_confirmation=input("did you complete all session-yes/no:")
        if completion_confirmation.strip().lower()=="yes":
            print("Great consistency")
        else:
            print("Try to improve tommorrow")
            
#step-6: Exam result checker
    elif choice=="3":
        python_marks=int(input("enter your python marks: "))
        math_marks=int(input("enter the math marks: "))
        English=int(input("enter the English marks: "))
        total_marks=python_marks+math_marks+English
        Average_marks=total_marks/3
        print("Total marks=",total_marks)
        print("Average Marks=",Average_marks)
        
        if Average_marks>=80:
            print("Final Grade:A")
        elif Average_marks>=70:
            print("Final Grade:B")
        elif Average_marks>=60:
            print("Final Grade:C")
        else:
            print("Final Grade:F")
#step-7: Monthly Expense Tracker
    elif choice=='4':
        food_expense=int(input("enter your monthly food expenses: "))
        internet_expense=int(input("enter your monthly internet expenses: "))
        transport_expense=int(input("enter your monthly transport expenses: "))
        other_expense=int(input("enter your monthly transport expenses: "))
        total_expenses=food_expense+internet_expense+transport_expense+other_expense
        remaining_pocket_money=monthly_pocket_money-total_expenses
        print("total expenses: ",total_expenses)
        print("remaining pocket money",remaining_pocket_money)
        if total_expenses>monthly_pocket_money:
            print("Budget limit cross")
        else:
            print("you managed your expenses well")
        
#step-8: Daily priblem Solver

    elif choice=='5':
        
        while True:
            print("========Sub Menu========")
            print("1.Even or odd checker")
            print("2.largest Number finder")
            print("3.Simple Sum Calculator")
            option=input("The option you want to go with 1/2/3: ")
            if option=='1':
                n=int(input("Enter the number: "))
                if n%2==0:
                    print(" Number is even")
                else:
                    print("Number is odd")
            elif option=='2':
                x=float(input("enter the first number: "))
                largest=x
      
                for i in range(2):
                    m=float(input(f" enter the {i+2} numer:"))
                    if m>largest:
                        largest=m
                    print("The largest  number is: ", largest)
            elif option=='3':
                total=0
                for i in range(2):
                    num=float(input(f"Enter the number{i+1} :"))
                    total+=num
                print("Summation of two numbers:",total)
            else:
                break
    elif choice=="6":
        break
#step-9: contdown Timer(while loop practice)

            
    
            
            
            
            
        
        
        
    