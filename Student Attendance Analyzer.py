import matplotlib.pyplot as plt

attendance = {
    "Present": 0,
    "Absent": 0
}

def mark_attendance():
    name = input("Enter student name: ")
    status = input("Enter status (P/A): ").upper()

    if status == "P":
        attendance["Present"] += 1
        print(name, "marked Present")
    elif status == "A":
        attendance["Absent"] += 1
        print(name, "marked Absent")
    else:
        print("Invalid input")

def show_report():
    labels = attendance.keys()
    values = attendance.values()

    plt.figure()
    plt.bar(labels, values)
    plt.title("Student Attendance Report")
    plt.xlabel("Status")
    plt.ylabel("Count")
    plt.show()

def attendance_system():
    while True:
        print("\n----- ATTENDANCE MENU -----")
        print("1. Mark Attendance")
        print("2. Show Report")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            show_report()
        elif choice == "3":
            print("Exiting Attendance System")
            break
        else:
            print("Invalid choice")

attendance_system()
