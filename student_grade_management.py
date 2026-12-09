import json
from dataclasses import dataclass, field
from pathlib import Path


def letter_grade(average: float) -> str:
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


@dataclass
class Student:
    name: str
    grades: dict[str, float] = field(default_factory=dict)

    @property
    def average(self) -> float | None:
        if not self.grades:
            return None
        return sum(self.grades.values()) / len(self.grades)


class GradeBook:
    def __init__(self, storage_path: Path):
        self.storage_path = storage_path
        self.students: dict[str, Student] = {}
        self.load()

    def load(self) -> None:
        if not self.storage_path.exists():
            return

        with self.storage_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("The grade data must contain a student object.")

        students: dict[str, Student] = {}
        for student_id, record in data.items():
            if (
                not isinstance(student_id, str)
                or not isinstance(record, dict)
                or not isinstance(record.get("name"), str)
                or not isinstance(record.get("grades"), dict)
            ):
                raise ValueError("The grade data contains an invalid student record.")

            grades = record["grades"]
            if any(
                not isinstance(subject, str)
                or not isinstance(score, (int, float))
                or isinstance(score, bool)
                or not 0 <= score <= 100
                for subject, score in grades.items()
            ):
                raise ValueError(f"The grade data for student {student_id} is invalid.")

            students[student_id] = Student(
                name=record["name"],
                grades={subject: float(score) for subject, score in grades.items()},
            )
        self.students = students

    def save(self) -> None:
        data = {
            student_id: {"name": student.name, "grades": student.grades}
            for student_id, student in self.students.items()
        }
        with self.storage_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def add_student(self, student_id: str, name: str) -> None:
        student_id = student_id.strip()
        name = name.strip()
        if not student_id or not name:
            raise ValueError("Student ID and name cannot be empty.")
        if student_id in self.students:
            raise ValueError(f"Student ID {student_id} already exists.")

        self.students[student_id] = Student(name)
        try:
            self.save()
        except OSError:
            del self.students[student_id]
            raise

    def record_grade(self, student_id: str, subject: str, score: float) -> None:
        student = self.students.get(student_id.strip())
        if student is None:
            raise ValueError("Student ID was not found.")
        subject = subject.strip()
        if not subject:
            raise ValueError("Subject cannot be empty.")
        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
            or not 0 <= score <= 100
        ):
            raise ValueError("Score must be between 0 and 100.")

        existing_subject = next(
            (name for name in student.grades if name.casefold() == subject.casefold()),
            subject,
        )
        previous_score = student.grades.get(existing_subject)
        student.grades[existing_subject] = float(score)
        try:
            self.save()
        except OSError:
            if previous_score is None:
                del student.grades[existing_subject]
            else:
                student.grades[existing_subject] = previous_score
            raise


def print_student_report(student_id: str, student: Student) -> None:
    print(f"\nStudent: {student.name} (ID: {student_id})")
    if not student.grades:
        print("No grades recorded yet.")
        return

    for subject, score in sorted(student.grades.items(), key=lambda item: item[0].casefold()):
        print(f"  {subject}: {score:g} ({letter_grade(score)})")
    average = student.average
    print(f"Average: {average:.2f} ({letter_grade(average)})")


def read_score() -> float:
    while True:
        try:
            score = float(input("Enter score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def main() -> None:
    try:
        gradebook = GradeBook(Path(__file__).with_name("student_grades.json"))
    except (OSError, ValueError) as error:
        print(f"Could not load grade data: {error}")
        return

    print("=" * 36)
    print("STUDENT GRADE MANAGEMENT")
    print("=" * 36)

    while True:
        print(
            "\n1. Add student"
            "\n2. Record or update a subject grade"
            "\n3. View student report"
            "\n4. List students"
            "\n5. View class summary"
            "\n6. Exit"
        )
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                student_id = input("Enter student ID: ")
                name = input("Enter student name: ")
                gradebook.add_student(student_id, name)
                print("Student added.")
            elif choice == "2":
                student_id = input("Enter student ID: ")
                subject = input("Enter subject: ")
                score = read_score()
                gradebook.record_grade(student_id, subject, score)
                print("Grade saved.")
            elif choice == "3":
                student_id = input("Enter student ID: ").strip()
                student = gradebook.students.get(student_id)
                if student is None:
                    print("Student ID was not found.")
                else:
                    print_student_report(student_id, student)
            elif choice == "4":
                if not gradebook.students:
                    print("No students have been added.")
                else:
                    for student_id, student in sorted(
                        gradebook.students.items(),
                        key=lambda item: item[1].name.casefold(),
                    ):
                        average = student.average
                        result = "No grades" if average is None else f"{average:.2f} ({letter_grade(average)})"
                        print(f"{student.name} | ID: {student_id} | {result}")
            elif choice == "5":
                students_with_grades = [
                    student for student in gradebook.students.values()
                    if student.average is not None
                ]
                if not students_with_grades:
                    print("No grades have been recorded.")
                else:
                    class_average = sum(
                        student.average for student in students_with_grades
                    ) / len(students_with_grades)
                    print(
                        f"Students with grades: {len(students_with_grades)}"
                        f"\nClass average: {class_average:.2f}"
                        f"\nClass grade: {letter_grade(class_average)}"
                    )
            elif choice == "6":
                print("Goodbye.")
                return
            else:
                print("Please choose an option from 1 to 6.")
        except ValueError as error:
            print(f"Could not complete the request: {error}")
        except OSError as error:
            print(f"Could not save grade data: {error}")


if __name__ == "__main__":
    main()
