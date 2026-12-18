
from db import create_tables, show_attendance
from register import register_student
from attendance import start_attendance
import subprocess
import sys

create_tables()

while True:

    print("\n================================")
    print(" FACE BASED STUDENT ATTENDANCE ")
    print("================================")

    print("1. Register Student")
    print("2. Train Face Recognition Model")
    print("3. Start Attendance")
    print("4. View Attendance Records")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        register_student()

    elif choice == "2":

        subprocess.run([sys.executable, "train.py"])

    elif choice == "3":

        start_attendance()

    elif choice == "4":

        show_attendance()

    elif choice == "5":

        print("Thank you!")
        break

    else:

        print("Invalid choice! Try again.")
