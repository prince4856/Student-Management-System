# ------------------------------------
# Student Management System
# Developed by: Prince Kumar
# IIT Patna BS
# Day-1
# ------------------------------------



# Store all students
students = []

def add_student():
    name=input("enter name")
    roll_no=int(input("enter roll no"))
    marks=int(input("enter marks"))

    student = {
                 "name": name,
                "roll_no": roll_no,
                "marks": marks
}

    students.append(student)
    print("student added successfully")


      


def display_students():
    if not students:
      print("not student found")
      return
    
    print("\n---------- student record----------")


    for student in students:
        print(student["name"])
        print(student["roll_no"])
        print(student["marks"])    

def calculate_average():

    if not students:
        print("No Student Found")
        return

    total = 0

    for student in students:
        total = total + student["marks"]

        average = total / len(students)
    print("Average marks :",average)


def search_student():
        roll_no=int(input("enter your roll no"))
        found=False

        for student in students:
            if student["roll_no"]== roll_no:
                print(student["name"])
                print(student["roll_no"])
                print(student["marks"])

                found=True
                break

        if not found:
            print("student not found")



def update_student():
    roll_no=int(input("enter roll number"))
    found =False

    for student in students:
        if student["roll_no"]== roll_no:
            new_marks=int(input("enter new_marks"))
            student["marks"]=new_marks
            print("student record update successfully")


            found=True
            break

    if not found:
            print("student not found")


def delete_student():
    roll_no=int(input("enter roll_no"))
    found=False

    for student in students:
        if student["roll_no"]==roll_no:
            students.remove(student)
            print("student deleted successfully")
            found =True
            break

    if not found:
        print("student not found")    


       



    





def main_menu():

    while True:
        print("\n========== Student Management System ==========")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Calculate Average")
        print("4. search students")
        print("5.update students")
        print("6.delete student")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            calculate_average()

        elif choice ==4:
            search_student()

        elif choice ==5:
            update_student()  

        elif choice==6:
            delete_student()      


        elif choice == 7:
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Please try again.")

main_menu()


