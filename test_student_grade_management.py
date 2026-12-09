import json
import unittest
from pathlib import Path
from unittest.mock import mock_open, patch

from student_grade_management import GradeBook, letter_grade


class GradeBookTests(unittest.TestCase):
    def make_gradebook(self):
        with patch.object(Path, "exists", return_value=False):
            return GradeBook(Path("grades.json"))

    def test_letter_grade_boundaries(self):
        self.assertEqual(letter_grade(90), "A")
        self.assertEqual(letter_grade(80), "B")
        self.assertEqual(letter_grade(70), "C")
        self.assertEqual(letter_grade(60), "D")
        self.assertEqual(letter_grade(59.99), "F")

    def test_grades_are_saved_and_loaded(self):
        gradebook = self.make_gradebook()
        with patch.object(GradeBook, "save"):
            gradebook.add_student("S001", "Alex")
            gradebook.record_grade("S001", "Math", 87)
            gradebook.record_grade("S001", "Science", 93)

        save_handle = mock_open()
        with patch.object(Path, "open", return_value=save_handle.return_value):
            gradebook.save()
        serialized = "".join(
            call.args[0] for call in save_handle.return_value.write.call_args_list
        )

        with patch.object(Path, "exists", return_value=True), patch.object(
            Path, "open", mock_open(read_data=serialized)
        ):
            loaded = GradeBook(Path("grades.json"))
        student = loaded.students["S001"]
        self.assertEqual(student.name, "Alex")
        self.assertEqual(student.average, 90)
        self.assertEqual(json.loads(serialized)["S001"]["grades"]["Math"], 87)

    def test_recording_same_subject_updates_existing_grade(self):
        gradebook = self.make_gradebook()
        with patch.object(GradeBook, "save"):
            gradebook.add_student("S001", "Alex")
            gradebook.record_grade("S001", "Math", 70)
            gradebook.record_grade("S001", "math", 80)

        self.assertEqual(gradebook.students["S001"].grades, {"Math": 80})

    def test_rejects_out_of_range_scores(self):
        gradebook = self.make_gradebook()
        with patch.object(GradeBook, "save"):
            gradebook.add_student("S001", "Alex")

        with self.assertRaises(ValueError):
            gradebook.record_grade("S001", "Math", 101)


if __name__ == "__main__":
    unittest.main()
