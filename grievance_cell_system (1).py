import mysql.connector
from datetime import datetime

# Database connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="2006",
    database="grievance_cell"
)

cursor = con.cursor()

# Student Registration
def register():
    print("\n--- Student Registration ---")
    name = input("Enter name: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    try:
        cursor.execute(
            "INSERT INTO students (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )
        con.commit()
        print("Registration successful!")
    except mysql.connector.IntegrityError:
        print("Email already registered.")

# Student Login
def student_login():
    print("\n--- Student Login ---")
    email = input("Enter email: ")
    password = input("Enter password: ")

    cursor.execute(
        "SELECT student_id, name FROM students WHERE email=%s AND password=%s",
        (email, password)
    )
    student = cursor.fetchone()

    if student:
        print("Welcome,", student[1])
        student_menu(student[0])
    else:
        print("Invalid email or password.")

# Submit Grievance
def submit_grievance(student_id):
    print("\n--- Submit Grievance ---")
    title = input("Enter grievance title: ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    cursor.execute("""
        INSERT INTO grievances
        (student_id, title, category, description)
        VALUES (%s, %s, %s, %s)
    """, (student_id, title, category, description))

    con.commit()
    print("Grievance submitted successfully!")

# View Student Grievances
def view_grievances(student_id):
    print("\n--- My Grievances ---")
    cursor.execute("""
        SELECT grievance_id, title, category, submission_date, status
        FROM grievances WHERE student_id=%s
    """, (student_id,))

    records = cursor.fetchall()

    if records:
        for row in records:
            print("\nGrievance ID:", row[0])
            print("Title:", row[1])
            print("Category:", row[2])
            print("Date:", row[3])
            print("Status:", row[4])
    else:
        print("No grievances found.")

# Student Menu
def student_menu(student_id):
    while True:
        print("\n--- Student Menu ---")
        print("1. Submit Grievance")
        print("2. View My Grievances")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            submit_grievance(student_id)
        elif choice == "2":
            view_grievances(student_id)
        elif choice == "3":
            print("Logged out successfully.")
            break
        else:
            print("Invalid choice.")

# Admin Login and Management
def admin_login():
    print("\n--- Admin Login ---")
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")

    if username == "admin" and password == "admin123":
        print("Admin login successful!")
        admin_menu()
    else:
        print("Invalid admin details.")

# View All Grievances
def view_all_grievances():
    cursor.execute("""
        SELECT grievance_id, student_id, title, category,
               description, submission_date, status
        FROM grievances
    """)
    records = cursor.fetchall()

    print("\n--- All Grievances ---")
    if records:
        for row in records:
            print("\nGrievance ID:", row[0])
            print("Student ID:", row[1])
            print("Title:", row[2])
            print("Category:", row[3])
            print("Description:", row[4])
            print("Date:", row[5])
            print("Status:", row[6])
    else:
        print("No grievances found.")

# Update Grievance Status
def update_status():
    print("\n--- Update Grievance Status ---")
    grievance_id = input("Enter grievance ID: ")
    print("1. Pending")
    print("2. In Progress")
    print("3. Resolved")
    print("4. Rejected")

    choice = input("Select new status: ")

    statuses = {
        "1": "Pending",
        "2": "In Progress",
        "3": "Resolved",
        "4": "Rejected"
    }

    if choice not in statuses:
        print("Invalid status choice.")
        return

    cursor.execute(
        "UPDATE grievances SET status=%s WHERE grievance_id=%s",
        (statuses[choice], grievance_id)
    )
    con.commit()

    if cursor.rowcount > 0:
        print("Status updated successfully!")
    else:
        print("Grievance ID not found.")

# Admin Menu
def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. View All Grievances")
        print("2. Update Grievance Status")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_all_grievances()
        elif choice == "2":
            update_status()
        elif choice == "3":
            print("Admin logged out.")
            break
        else:
            print("Invalid choice.")

# Main Menu
def main():
    while True:
        print("\n===== GRIEVANCE CELL MANAGEMENT SYSTEM =====")
        print("1. Student Registration")
        print("2. Student Login")
        print("3. Admin Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            student_login()
        elif choice == "3":
            admin_login()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice.")

try:
    main()
finally:
    cursor.close()
    con.close()
