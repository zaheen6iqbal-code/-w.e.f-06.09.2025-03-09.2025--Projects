# ===== University Management System =====

students = []      # List to store student dictionaries
courses = []       # List to store course dictionaries
teachers = [       # Predefined teachers list
    {"name": "Dr. Ahmed"},
    {"name": "Prof. Khan"},
    {"name": "Ms. Fatima"}
]

while True:
    print("\n===== University Management System =====")
    print("1. Add Student")
    print("2. Add Course")
    print("3. Enroll Student")
    print("4. Assign Teacher")
    print("5. View Students")
    print("6. View Teachers")
    print("7. Exit")

    choice = input("Enter your choice: ")

#adding students
    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll No: ")
        dept = input("Enter Department: ")
        student = {"name": name, "roll": roll, "department": dept, "courses": []}
        students.append(student)
        print("Student added successfully!")

#adding course
    elif choice == "2":
        cname = input("Enter Course Name: ")
        credit = input("Enter Credit Hours: ")
        course = {"name": cname, "credit_hours": credit, "teacher": None}
        courses.append(course)
        print("Course added successfully!")

#enrolling students
    elif choice == "3":
        if len(students) == 0:
            print("No students available! Add students first.")
        elif len(courses) == 0:
            print("No courses available! Add courses first.")
        else:
            print("\n--- Students List ---")
            for i in range(len(students)):
                print(f"{i+1}. {students[i]['name']} ({students[i]['roll']})")
            
            stu_choice = int(input("Select a student (number): ")) - 1
            if stu_choice >= 0 and stu_choice < len(students):
                print("\n--- Courses List ---")
                for i in range(len(courses)):
                    print(f"{i+1}. {courses[i]['name']} ({courses[i]['credit_hours']} Credit Hours)")
                
                course_choice = int(input("Select a course (number): ")) - 1
                if course_choice >= 0 and course_choice < len(courses):
                    students[stu_choice]["courses"].append(courses[course_choice]["name"])
                    print("Student enrolled successfully!")
                else:
                    print("Invalid course choice, try again.")
            else:
                print("Invalid student choice, try again.")

#assigning teacher
    elif choice == "4":
        if len(courses) == 0:
            print("No courses available! Add courses first.")
        else:
            print("\n--- Teachers List ---")
            for i in range(len(teachers)):
                print(f"{i+1}. {teachers[i]['name']}")
            
            t_choice = int(input("Select a teacher (number): ")) - 1
            if t_choice >= 0 and t_choice < len(teachers):
                print("\n--- Courses List ---")
                for i in range(len(courses)):
                    print(f"{i+1}. {courses[i]['name']}")
                
                c_choice = int(input("Select a course (number): ")) - 1
                if c_choice >= 0 and c_choice < len(courses):
                    courses[c_choice]["teacher"] = teachers[t_choice]["name"]
                    print("Teacher assigned successfully!")
                else:
                    print("Invalid course choice, try again.")
            else:
                print("Invalid teacher choice, try again.")

#tocheck student added
    elif choice == "5":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\n--- Students Details ---")
            for stu in students:
                print(f"\nName: {stu['name']}")
                print(f"Roll No: {stu['roll']}")
                print(f"Department: {stu['department']}")
                if len(stu["courses"]) > 0:
                    print("Enrolled Courses:")
                    for c in stu["courses"]:
                        print(f" - {c}")
                else:
                    print("No courses enrolled.")

#to view teacher
    elif choice == "6":
        if len(courses) == 0:
            print("No courses found.")
        else:
            print("\n--- Courses & Teachers ---")
            for crs in courses:
                if crs["teacher"] is None:
                    print(f"{crs['name']} ({crs['credit_hours']} Credit Hours) : Teacher not assigned")
                else:
                    print(f"{crs['name']} ({crs['credit_hours']} Credit Hours) : {crs['teacher']}")

#exit
    elif choice == "7":
        print("Exiting University Management System.")
        break

#invalid
    else:
        print("Invalid choice, try again.")
