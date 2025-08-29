# Computer Science Student Only Grade System (Console, with strict Section Validation)

students = []  # list to store student records

"""
What makes this system so unique? This system has a validation for
sections which you can see at line 11-16. It has this list of valid section 
where the user can only a CS Student.

Also, we are able to finished this system wiith the help some AI tools and VS Code Extensions (GitHub CoPilot, Qodo Gen, and Better Comments).
These AI tools and VS Code Extensions helps us with understanding and writing the program for this activity. Addtionally, the said AI 
tools that we used helps us with structuring and indentations.
"""

# Allowed sections
valid_sections = [
    "1-CS1","1-CS2","1-CS3","1-CS4","1-CS5",
    "2-CS1","2-CS2","2-CS3",
    "3-CS1","3-CS2","3-CS3",
    "4-CS1","4-CS2","4-CS3"
]

def get_valid_section():
    while True:
        section = input("Enter section: ").upper()
        if section in valid_sections:
            return section
        else:
            print("----- Invalid section! Please enter a valid section. -----")
            print("Valid sections: 1-CS1 to 1-CS5, 2-CS1 to 2-CS3, 3-CS1 to 3-CS3, 4-CS1 to 4-CS3\n")

def add_student():
    print("----- ADD STUDENT -----")
    name = input("Enter student name: ")
    section = get_valid_section()   # validation always runs here
    try:
        prelim = float(input("Enter prelim grade: "))
        midterm = float(input("Enter midterm grade: "))
        final = float(input("Enter final grade: "))
        average = (prelim + midterm + final) / 3

        student = {
            "name": name,
            "section": section,
            "prelim": prelim,
            "midterm": midterm,
            "final": final,
            "average": average
        }
        students.append(student)
        print("----- Student Added Successfully! -----\n")
    except:
        print("----- Error: Please enter valid grades! -----\n")

def display_students():
    print("----- STUDENT RECORDS -----")
    if len(students) == 0:
        print("No students found.\n")
    else:
        print("No | Name        | Section | Prelim | Midterm | Final | Average")
        print("---------------------------------------------------------------")
        for i, s in enumerate(students):
            print(f"{i+1:<2} | {s['name']:<10} | {s['section']:<7} | {s['prelim']:<6} | {s['midterm']:<7} | {s['final']:<5} | {s['average']:.2f}") #This is the main part: it loops through the list students.
        print("---------------------------------------------------------------\n")

def update_student():
    print("----- UPDATE STUDENT -----")
    display_students()
    if len(students) > 0:
        try:
            num = int(input("Enter student number to update: ")) - 1 #python list starts at 1 so if the student number is 1 it should be deducted by 1 so you are callling index 0.
            if 0 <= num < len(students):
                name = input("Enter new name (leave blank to keep): ")
                section = input("Enter new section (leave blank to keep): ").upper()
                prelim = input("Enter new prelim grade (leave blank to keep): ")
                midterm = input("Enter new midterm grade (leave blank to keep): ")
                final = input("Enter new final grade (leave blank to keep): ")

                if name:
                    students[num]["name"] = name
                if section:
                    if section in valid_sections:
                        students[num]["section"] = section
                    else:
                        print("----- Invalid section! Section not updated. -----")
                        print("Valid sections: 1-CS1 to 1-CS5, 2-CS1 to 2-CS3, 3-CS1 to 3-CS3, 4-CS1 to 4-CS3\n")

                if prelim: students[num]["prelim"] = float(prelim)
                if midterm: students[num]["midterm"] = float(midterm)
                if final: students[num]["final"] = float(final)

                students[num]["average"] = (students[num]["prelim"] + students[num]["midterm"] + students[num]["final"]) / 3 #for average

                print("----- Student Updated Successfully! -----\n")
            else:
                print("Invalid student number!\n")
        except:
            print("Error: Invalid input!\n")

def delete_student():
    print("----- DELETE STUDENT -----")
    display_students()
    if len(students) > 0:
        try:
            num = int(input("Enter student number to delete: ")) - 1 #python list starts at 1 so if the student number is 1 it should be deducted by 1 so you are callling index 0.
            if 0 <= num < len(students):
                removed = students.pop(num)
                print(f"----- Student {removed['name']} Deleted Successfully! -----\n")
            else:
                print("Invalid student number!\n")
        except:
            print("Error: Invalid input!\n")

#main interface
def main_menu():
    while True:
        print("=======================================")
        print("        CS STUDENT GRADE SYSTEM")
        print("=======================================")
        print("1 - Add Student")
        print("2 - Display Students")
        print("3 - Update Student")
        print("4 - Delete Student")
        print("5 - Exit")
        print("=======================================")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("----- Exiting System. Goodbye! -----")
            break
        else:
            print("Invalid choice, try again!\n")

# Run the system
main_menu()
