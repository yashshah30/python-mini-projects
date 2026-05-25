print("MENU:")
print("1. Add student")
print("2. Show all students")
print("3. Exit")

students = []

while True:

    
    choice = int(input("Enter choice: "))

    if choice == 1:

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        marks = int(input("Enter marks: "))

        student = {
            "name": name,
            "age": age,
            "marks": marks
        }

        students.append(student)

    elif choice == 2:

        print(students)

    elif choice == 3:

        break