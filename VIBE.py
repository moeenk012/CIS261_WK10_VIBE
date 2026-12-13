#Moeen Khan
#CIS261
#WK10 VIBE Coding

# VIBE prompt: Create a Student Grade Calculator using a Student class.
# Calculate the average and grade from three scores and save pipe-delimited records.
import sys

FILE_NAME = "student_grades.txt"


class Student:
    def __init__(self, name, id, test1, test2, test3):
        self.name = name
        self.id = id
        self.scores = (test1, test2, test3)
        self.average = sum(self.scores) / 3
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        for minimum, grade in [(90, "A"), (80, "B"), (70, "C"), (60, "D")]:
            if self.average >= minimum:
                return grade
        return "F"

    def record(self):
        scores = "|".join(f"{score:.2f}" for score in self.scores)
        return f"{self.name}|{self.id}|{scores}|{self.average:.2f}|{self.grade}"


def load_students():
    students = []
    try:
        with open(FILE_NAME, encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                name, sid, t1, t2, t3, average, grade = line.strip().split("|")
                scores = [float(value) for value in (t1, t2, t3)]
                if not name or not sid or not all(0 <= s <= 100 for s in scores):
                    raise ValueError("Invalid student record")
                students.append(Student(name, sid, *scores))
    except FileNotFoundError:
        pass
    except (OSError, ValueError) as error:
        print(f"Error loading records: {error}")
        return None
    return students


def save_students(students):
    print("\nSaving records...")
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                print(student.record(), file=file)
    except OSError as error:
        print(f"Error saving records: {error}")
        return False
    print(f"✓ Saved {len(students)} student record(s) to file.")
    return True


def heading(title, width=60):
    print("\n" + "=" * width)
    print(title)
    print("=" * width)


def read_field(prompt):
    while True:
        value = input(prompt).strip()
        if value and "|" not in value:
            return value
        print("Enter a nonempty value without the | character.")


def read_score(number):
    while True:
        try:
            score = float(input(f"Enter Test {number} score: "))
            if 0 <= score <= 100:
                return round(score, 2)
        except ValueError:
            pass
        print("Enter a score between 0 and 100.")


def add_student(students):
    heading("ADD NEW STUDENT")
    name = read_field("Enter student name: ")
    sid = read_field("Enter student ID: ")
    scores = [read_score(number) for number in range(1, 4)]
    student = Student(name, sid, *scores)
    students.append(student)
    print(f"\n✓ Added student: {name} (ID: {sid})")
    print(f"  Average: {student.average:.2f} | Grade: {student.grade}")


# VIBE refinement: Match the sample table and show every score to two decimals.
def display_students(students):
    heading("ALL STUDENT RECORDS", 100)
    row = "{:<21}{:<13}{:<11}{:<11}{:<11}{:<11}{}"
    print(row.format("Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"))
    print("-" * 100)
    for student in students:
        scores = [f"{score:.2f}" for score in student.scores]
        print(row.format(student.name, student.id, *scores,
                         f"{student.average:.2f}", student.grade))
    print("=" * 100)
    print(f"Total students: {len(students)}")


def search_student(students):
    heading("SEARCH STUDENT")
    query = input("Enter student name to search: ").strip().lower()
    matches = [s for s in students if s.name.lower() == query]
    if not matches:
        print(f"No student found with name: {query}")
    for student in matches:
        print("\nFound student:")
        print(f"  Name: {student.name}")
        print(f"  ID: {student.id}")
        for number, score in enumerate(student.scores, 1):
            print(f"  Test {number}: {score:.2f}")
        print(f"  Average: {student.average:.2f}")
        print(f"  Grade: {student.grade}")


def class_statistics(students):
    heading("CLASS STATISTICS")
    if not students:
        print("No student records found.")
        return
    average = sum(s.average for s in students) / len(students)
    highest = max(students, key=lambda s: s.average)
    lowest = min(students, key=lambda s: s.average)
    print(f"\nClass Average: {average:.2f}")
    print(f"Highest Average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest Average: {lowest.average:.2f} ({lowest.name})")
    print("\nGrade Distribution:")
    grades = [s.grade for s in students]
    for grade in sorted(set(grades), key=grades.count, reverse=True):
        print(f"  {grade}: {grades.count(grade)} student(s)")


# VIBE refinement: Handle the ESC key in a terminal and typed ESC in web editors.
def menu_choice():
    heading("STUDENT GRADE CALCULATOR")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit (or press ESC)")
    print("=" * 60)
    prompt = "Select an option (1-5) or press ESC to exit: "
    if sys.stdin.isatty() and sys.platform == "win32":
        import msvcrt
        print(prompt, end="", flush=True)
        choice = msvcrt.getwch()
        print("^[" if choice == "\x1b" else choice)
        return choice
    if sys.stdin.isatty() and sys.platform in ("linux", "darwin"):
        import termios
        import tty
        fd = sys.stdin.fileno()
        settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            print(prompt, end="", flush=True)
            choice = sys.stdin.read(1)
            print("^[" if choice == "\x1b" else choice)
            return choice
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, settings)
    return input(prompt).strip().lower()


def main():
    heading("WELCOME TO STUDENT GRADE CALCULATOR")
    students = load_students()
    if students is None:
        return
    actions = {"1": add_student, "2": display_students,
               "3": search_student, "4": class_statistics}
    while True:
        choice = menu_choice()
        if choice in ("5", "\x1b", "esc"):
            if save_students(students):
                print("Thank you for using Student Grade Calculator!")
                break
        elif choice in actions:
            actions[choice](students)
        elif choice.strip():
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

