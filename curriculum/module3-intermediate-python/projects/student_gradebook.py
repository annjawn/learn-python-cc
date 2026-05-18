"""
Mini Project: Student Gradebook
=================================
Build a Gradebook class that manages student grades,
saves them to a file, and loads them back on startup.

This combines: classes, dicts, file I/O, and error handling.

Run with: uv run python curriculum/module3-intermediate-python/projects/student_gradebook.py
"""

GRADES_FILE = "grades.txt"


class Gradebook:
    """A gradebook for a class. Stores student names and their scores."""

    def __init__(self):
        """Sets up an empty gradebook and loads existing data from file."""
        self.grades = {}  # {"StudentName": [score1, score2, ...]}
        self.load()       # Try to load from file on startup

    def add_grade(self, name, score):
        """
        Adds a score for a student.
        If the student doesn't exist yet, create their record.
        Score must be between 0 and 100.
        """
        # TODO: validate score is 0-100, print warning if not
        # TODO: if name not in self.grades: add them with an empty list
        # TODO: append score to that student's list
        # TODO: print "Grade added for [name]: [score]"
        pass

    def get_average(self, name):
        """Returns the average score for a student, or None if not found."""
        # TODO: check if name exists
        # TODO: calculate and return the average of their scores
        # Hint: sum(list) / len(list)
        pass

    def class_average(self):
        """Returns the average of ALL students' averages."""
        # TODO: if gradebook is empty, return 0
        # TODO: calculate average of all get_average() results
        pass

    def top_student(self):
        """Returns the name of the student with the highest average."""
        # TODO: find and return the name with the highest average
        pass

    def display_report(self):
        """Prints a full gradebook report."""
        print("\n=== GRADEBOOK REPORT ===")
        if not self.grades:
            print("No grades recorded yet.")
            return
        # TODO: for each student, print name, their scores, and their average
        # Format: "Arjun: [95, 88, 92] — Avg: 91.7"
        # TODO: print class average at the bottom
        pass

    def save(self):
        """Saves all grades to GRADES_FILE."""
        # Format each line as: "Name:score1,score2,score3"
        # TODO: open GRADES_FILE with "w"
        # TODO: write each student's data
        # TODO: print "Grades saved."
        pass

    def load(self):
        """Loads grades from GRADES_FILE. Silently skips if file doesn't exist."""
        # TODO: try to open GRADES_FILE
        # TODO: parse each line: split on ":", then split scores on ","
        # TODO: convert score strings to ints, store in self.grades
        # TODO: except FileNotFoundError: just pass (start fresh)
        pass


# ------------------------------------------------------------------
# DEMO
# ------------------------------------------------------------------

gb = Gradebook()

gb.add_grade("Arjun", 95)
gb.add_grade("Arjun", 88)
gb.add_grade("Arjun", 92)
gb.add_grade("Zara", 78)
gb.add_grade("Zara", 85)
gb.add_grade("Marcus", 60)
gb.add_grade("Marcus", 72)
gb.add_grade("Marcus", 68)

gb.display_report()
print(f"\nTop student: {gb.top_student()}")

gb.save()
print("\n--- Loading fresh Gradebook from file ---")
gb2 = Gradebook()
gb2.display_report()
