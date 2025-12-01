# این فایل نقطه ورود برنامه است
# منوی CLI نمایش داده می شود و کاربر می تواند دانش آموزان را اضافه کند
# نمره ثبت کند، لیست را ببندد یا خارج شود

import sys
from student import Student
import storage


def show_menu():
    """Display menu"""
    # چاپ منوی اصلی
    print("\n=== Student Score Tracker ===")
    print("1. Add Student")
    print("2. Add Score for Student")
    print("3. List Students")
    print("4. Exit")


def handle_add_student():
    """Add a new student."""
    # اضافه کردن دانش آموز جدید
    name = input("Student name: ")

    students = storage.load_students()
    new_student = Student(name)
    students.append(new_student.to_dict())

    storage.save_students(students)
    print("Student Added!")


def handle_add_score():
    """Assign a score to an existing student."""
    # اضافه کردن نمره برای دانش آموز
    students = storage.load_students()

    name = input("Student name: ")

    # پیدا کردن نام در لیست
    for s in students:
        if s["name"] == name:
            score = float(input("Score: "))
            s["scores"].append(score)
            storage.save_students(students)
            print("Score added!")
            return

    print("Student not found.")


def handle_list_students():
    """List all students with averages."""
    # نمایش منظم دانش آموزان + میانگین نمره
    students = storage.load_students()

    if not students:
        print("No students found")
        return

    print("\n--- Students ---")
    for s in students:
        avg = sum(s['scores']) / len(s['scores']) if s['scores'] else 0
        print(f"{s['name']} -- Scores: {s['scores']} | Average: {avg:.2f}")


def run():
    """Main loop"""
    # حلقه اصلی برنامه
    while True:
        show_menu()
        choice = input("Your choice: ")

        if choice == '1':
            handle_add_student()
        elif choice == '2':
            handle_add_score()
        elif choice == '3':
            handle_list_students()
        elif choice == '4':
            sys.exit()
        else:
            print("Invalid option!")


if __name__ == "__main__":
    run()
