
students = []

def add_student(name, marks):
    student = {
        "name": name,
        "marks": marks
    }
    students.append(student)
    print(f"{name} added successfully!")


def display_students():
    print("\nStudent Records")

    for student in students:
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}")


def find_student(name):
    for student in students:
        if student["name"].lower() == name.lower():
            return student

    return None
def calculate_average():
    if not students:
        return 0

    total = sum(student["marks"] for student in students)
    return total / len(students)


print("Average:", calculate_average())


add_student("Manoj", 85)
add_student("Rahul", 90)

display_students()
