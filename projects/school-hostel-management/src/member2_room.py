"""
MEMBER 2 — ROOM CLASS
File: member2_room.py

Responsibility:
- Store room number and capacity
- Track student IDs in a room
- Calculate available beds
- Reject duplicate allocations and full-room allocations

AI assistance declaration:
ChatGPT (OpenAI) assisted with planning, drafting and explaining parts of this
code. The student owner must review, test and understand every line submitted.
"""

class Room:
    """Represents one hostel room and the students allocated to it."""

    def __init__(self, room_number, capacity, student_ids=None):
        self.room_number = str(room_number).strip()
        self.capacity = int(capacity)

        if self.capacity < 1:
            raise ValueError("Room capacity must be at least 1.")

        self.student_ids = list(student_ids or [])

        if len(self.student_ids) > self.capacity:
            raise ValueError("The number of students cannot exceed room capacity.")

    @property
    def available_beds(self):
        """Calculate the number of beds that are not occupied."""
        return self.capacity - len(self.student_ids)

    def add_student(self, student_id):
        """Add a student if the ID is new and a bed is available."""
        student_id = str(student_id)

        if student_id in self.student_ids:
            return False

        if self.available_beds <= 0:
            return False

        self.student_ids.append(student_id)
        return True

    def remove_student(self, student_id):
        """Remove a student from this room."""
        student_id = str(student_id)

        if student_id not in self.student_ids:
            return False

        self.student_ids.remove(student_id)
        return True
