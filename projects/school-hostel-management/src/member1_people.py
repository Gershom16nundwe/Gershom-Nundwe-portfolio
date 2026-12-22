"""
MEMBER 1 — PEOPLE CLASSES
File: member1_people.py

Responsibility:
- Person parent class
- Student child class
- Warden child class

AI assistance declaration:
ChatGPT (OpenAI) assisted with planning, drafting and explaining parts of this
code. The student owner must review, test and understand every line submitted.
"""

class Person:
    """Parent class containing information shared by students and wardens."""

    def __init__(self, person_id, name, phone=""):
        self.person_id = str(person_id).strip()
        self.name = str(name).strip()
        self.phone = str(phone).strip()

    def describe(self):
        """Return a general description of this person."""
        return f"{self.person_id} - {self.name}"


class Student(Person):
    """Student inherits common details from Person."""

    def __init__(self, student_id, name, grade, phone="", room_number=None):
        super().__init__(student_id, name, phone)
        self.grade = str(grade).strip()
        self.room_number = room_number

    def assign_room(self, room_number):
        """Record the room assigned to this student."""
        self.room_number = str(room_number)

    def leave_room(self):
        """Clear the student's room assignment."""
        self.room_number = None

    def describe(self):
        """Override Person.describe() with student-specific information."""
        room = self.room_number if self.room_number else "Not allocated"
        return f"Student: {self.name} | Grade: {self.grade} | Room: {room}"


class Warden(Person):
    """Warden inherits common details from Person."""

    def __init__(self, warden_id, name, hostel_block, phone=""):
        super().__init__(warden_id, name, phone)
        self.hostel_block = str(hostel_block).strip()

    def describe(self):
        """Override Person.describe() with warden-specific information."""
        return f"Warden: {self.name} | Block: {self.hostel_block}"
