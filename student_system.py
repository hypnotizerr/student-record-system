import mysql.connector

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Kielkiel200220",
    database = "student_db" 

)

cursor = db.cursor()


def add_student():
    name = input("What is your name: ")
    age = input("age: ")
    course = input("What is your course: ")

    sql = "INSERT INTO Students (name, age, course) VALUES (%s, %s, %s)"
    values = (name, age, course)

    cursor.execute(sql, values)
    db.commit()

    print("Student Added Successfully!")

# VIEW STUDENTS
def view_students():
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\n--- STUDENT LIST ---")

    for row in records:
        print(row)

# UPDATE STUDENT
def update_student():
    student_id = int(input("Enter Student ID to Update: "))

    new_name = input("Enter New Name: ")
    new_age = int(input("Enter New Age: "))
    new_course = input("Enter New Course: ")

    sql = """
    UPDATE students
    SET name=%s, age=%s, course=%s
    WHERE id=%s
    """

    values = (new_name, new_age, new_course, student_id)

    cursor.execute(sql, values)
    db.commit()

    print("Student Updated Successfully!")

# DELETE STUDENT
def delete_student():
    student_id = int(input("Enter Student ID to Delete: "))

    sql = "DELETE FROM students WHERE id=%s"
    value = (student_id,)

    cursor.execute(sql, value)
    db.commit()

    print("Student Deleted Successfully!")

# SEARCH STUDENT
def search_student():
    keyword = input("Enter Student Name: ")

    sql = "SELECT * FROM students WHERE name LIKE %s"
    value = ("%" + keyword + "%",)

    cursor.execute(sql, value)

    results = cursor.fetchall()

    for row in results:
        print(row)

# MENU
while True:
    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")




      


