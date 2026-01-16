import mysql.connector

# connecting to mysql database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="college"
)

cursor = connection.cursor()

while True:
    print("\n --- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

  
    if choice == "1":
        roll = int(input("Enter roll number: "))
        name = input("Enter name: ")
        dept = input("Enter department: ")
        marks = int(input("Enter marks: "))

        sql = "INSERT INTO students (roll_no, name, department, marks) VALUES (%s, %s, %s, %s)"
        data = (roll, name, dept, marks)

        cursor.execute(sql, data)
        connection.commit()

        print("Student added successfully!")

  
    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        print("\n--- Student Records ---")
        for row in rows:
            print(row)

    elif choice == "3":
        roll = int(input("Enter roll number to search: "))

        sql = "SELECT * FROM students WHERE roll_no = %s"
        cursor.execute(sql, (roll,))
        result = cursor.fetchone()

        if result:
            print("\nStudent Found:", result)
        else:
            print("\nStudent not found")

  
    elif choice == "4":
        roll = int(input("Enter roll number to delete: "))

        sql = "DELETE FROM students WHERE roll_no = %s"
        cursor.execute(sql, (roll,))
        connection.commit()

        print("Student deleted successfully!")

   
    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")

cursor.close()
connection.close()
