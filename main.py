# ==========================================
# SMART CAMPUS INFORMATION SYSTEM
# Tkinter Mini Project
# ==========================================

from tkinter import *
from tkinter import messagebox
import os

# Dictionary to store student data
students = {}

# ==========================================
# CREATE WINDOW
# ==========================================

window = Tk()

window.title("Smart Campus Information System")
window.geometry("700x700")
window.configure(bg="lightblue")

# ==========================================
# FUNCTIONS
# ==========================================

# -------- REGISTER STUDENT --------
def save_student():

    name = name_entry.get()
    usn = usn_entry.get()
    course = course_entry.get()

    try:
        marks = int(marks_entry.get())

    except ValueError:
        messagebox.showerror(
            "Error",
            "Marks must be numbers only"
        )
        return

    # Grade Calculation
    if marks >= 90:
        grade = "A"

    elif marks >= 75:
        grade = "B"

    elif marks >= 50:
        grade = "C"

    else:
        grade = "Fail"

    # Store Data
    students[usn] = {
        "name": name,
        "course": course,
        "marks": marks,
        "grade": grade
    }

    # Save to File
    file = open("student_records.txt", "a")

    file.write(
        usn + "," +
        name + "," +
        course + "," +
        str(marks) + "," +
        grade + "\n"
    )

    file.close()

    messagebox.showinfo(
        "Success",
        "Student Registered Successfully"
    )

    clear_entries()


# -------- SEARCH STUDENT --------
def search_student():

    usn = usn_entry.get()

    if usn in students:

        data = students[usn]

        messagebox.showinfo(
            "Student Found",

            "Name : " + data["name"] +
            "\nCourse : " + data["course"] +
            "\nMarks : " + str(data["marks"]) +
            "\nGrade : " + data["grade"]
        )

    else:
        messagebox.showerror(
            "Error",
            "Student Not Found"
        )


# -------- DISPLAY ALL STUDENTS --------
def display_students():

    if len(students) == 0:

        messagebox.showwarning(
            "Warning",
            "No Student Records Found"
        )

        return

    all_students = ""

    for usn, data in students.items():

        all_students += (
            "USN : " + usn +
            "\nName : " + data["name"] +
            "\nCourse : " + data["course"] +
            "\nMarks : " + str(data["marks"]) +
            "\nGrade : " + data["grade"] +
            "\n----------------------\n"
        )

    messagebox.showinfo(
        "Student Records",
        all_students
    )


# -------- SORT STUDENTS --------
def sort_students():

    if len(students) == 0:

        messagebox.showwarning(
            "Warning",
            "No Data Available"
        )

        return

    sorted_data = sorted(
        students.items(),
        key=lambda x: x[1]["marks"],
        reverse=True
    )

    result = ""

    for usn, data in sorted_data:

        result += (
            usn + " - " +
            data["name"] + " - " +
            str(data["marks"]) + "\n"
        )

    messagebox.showinfo(
        "Students Sorted by Marks",
        result
    )


# -------- FEE CALCULATION --------
def calculate_fee():

    tuition_fee = 25000
    lab_fee = 5000
    exam_fee = 2000

    total_fee = tuition_fee + lab_fee + exam_fee

    messagebox.showinfo(
        "Fee Details",

        "Tuition Fee : 25000"
        "\nLab Fee : 5000"
        "\nExam Fee : 2000"
        "\n----------------"
        "\nTotal Fee : " + str(total_fee)
    )


# -------- COURSE ENROLLMENT --------
def enroll_course():

    usn = usn_entry.get()
    new_course = course_entry.get()

    if usn in students:

        students[usn]["course"] = new_course

        messagebox.showinfo(
            "Success",
            "Course Updated Successfully"
        )

    else:

        messagebox.showerror(
            "Error",
            "Student Not Found"
        )


# -------- LOAD FILE RECORDS --------
def load_records():

    try:

        file = open("student_records.txt", "r")

        data = file.readlines()

        records = ""

        for line in data:
            records += line

        file.close()

        messagebox.showinfo(
            "File Records",
            records
        )

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "student_records.txt not found"
        )


# -------- DIRECTORY SCANNING --------
def scan_directory():

    try:

        files = os.listdir()

        result = ""

        for file in files:
            result += file + "\n"

        messagebox.showinfo(
            "Directory Files",
            result
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


# -------- CLEAR ENTRY BOXES --------
def clear_entries():

    name_entry.delete(0, END)
    usn_entry.delete(0, END)
    course_entry.delete(0, END)
    marks_entry.delete(0, END)


# ==========================================
# TITLE
# ==========================================

title = Label(
    window,
    text="SMART CAMPUS INFORMATION SYSTEM",
    font=("Arial", 18, "bold"),
    bg="lightblue",
    fg="darkblue"
)

title.pack(pady=20)

# ==========================================
# NAME
# ==========================================

Label(
    window,
    text="Enter Student Name",
    font=("Arial", 12),
    bg="lightblue"
).pack()

name_entry = Entry(
    window,
    width=30,
    font=("Arial", 12)
)

name_entry.pack(pady=5)

# ==========================================
# USN
# ==========================================

Label(
    window,
    text="Enter Student USN",
    font=("Arial", 12),
    bg="lightblue"
).pack()

usn_entry = Entry(
    window,
    width=30,
    font=("Arial", 12)
)

usn_entry.pack(pady=5)

# ==========================================
# COURSE
# ==========================================

Label(
    window,
    text="Enter Course",
    font=("Arial", 12),
    bg="lightblue"
).pack()

course_entry = Entry(
    window,
    width=30,
    font=("Arial", 12)
)

course_entry.pack(pady=5)

# ==========================================
# MARKS
# ==========================================

Label(
    window,
    text="Enter Marks",
    font=("Arial", 12),
    bg="lightblue"
).pack()

marks_entry = Entry(
    window,
    width=30,
    font=("Arial", 12)
)

marks_entry.pack(pady=5)

# ==========================================
# BUTTONS
# ==========================================

Button(
    window,
    text="Register Student",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    width=20,
    command=save_student
).pack(pady=10)

Button(
    window,
    text="Search Student",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    width=20,
    command=search_student
).pack(pady=10)

Button(
    window,
    text="Display Students",
    font=("Arial", 12, "bold"),
    bg="purple",
    fg="white",
    width=20,
    command=display_students
).pack(pady=10)

Button(
    window,
    text="Sort Students",
    font=("Arial", 12, "bold"),
    bg="orange",
    fg="white",
    width=20,
    command=sort_students
).pack(pady=10)

Button(
    window,
    text="Calculate Fee",
    font=("Arial", 12, "bold"),
    bg="brown",
    fg="white",
    width=20,
    command=calculate_fee
).pack(pady=10)

Button(
    window,
    text="Enroll Course",
    font=("Arial", 12, "bold"),
    bg="darkgreen",
    fg="white",
    width=20,
    command=enroll_course
).pack(pady=10)

Button(
    window,
    text="Load File Records",
    font=("Arial", 12, "bold"),
    bg="darkred",
    fg="white",
    width=20,
    command=load_records
).pack(pady=10)

Button(
    window,
    text="Scan Directory",
    font=("Arial", 12, "bold"),
    bg="black",
    fg="white",
    width=20,
    command=scan_directory
).pack(pady=10)

# ==========================================
# RUN WINDOW
# ==========================================

window.mainloop()