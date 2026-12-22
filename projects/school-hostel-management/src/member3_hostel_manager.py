"""
MEMBER 3 — HOSTEL MANAGER
File: member3_hostel_manager.py

Responsibility:
- Register and find students and wardens
- Add rooms
- Allocate rooms and check students out
- Save and load records using JSON

AI assistance declaration:
ChatGPT (OpenAI) assisted with planning, drafting and explaining parts of this
code. The student owner must review, test and understand every line submitted.
"""

import json
from pathlib import Path

from member1_people import Student, Warden
from member2_room import Room


class HostelManager:
    """Coordinates the main operations of the hostel management system."""

    def __init__(self, data_file="hostel_data.json"):
        self.students = {}
        self.wardens = {}
        self.rooms = {}
        self.data_file = Path(data_file)

    def register_student(self, student):
        if student.person_id in self.students or student.person_id in self.wardens:
            raise ValueError("That ID is already in use.")
        self.students[student.person_id] = student

    def register_warden(self, warden):
        if warden.person_id in self.students or warden.person_id in self.wardens:
            raise ValueError("That ID is already in use.")
        self.wardens[warden.person_id] = warden

    def add_room(self, room):
        if room.room_number in self.rooms:
            raise ValueError("That room already exists.")
        self.rooms[room.room_number] = room

    def find_student(self, student_id):
        return self.students.get(str(student_id).strip())

    def find_warden(self, warden_id):
        return self.wardens.get(str(warden_id).strip())

    def find_person(self, person_id):
        person_id = str(person_id).strip()
        return self.students.get(person_id) or self.wardens.get(person_id)

    def allocate_room(self, student_id, room_number):
        student = self.find_student(student_id)
        room = self.rooms.get(str(room_number).strip())

        if student is None:
            raise ValueError("Student ID was not found.")
        if room is None:
            raise ValueError("Room number was not found.")
        if student.room_number:
            raise ValueError("This student already has a room.")
        if not room.add_student(student.person_id):
            raise ValueError("The room is full or the student is already allocated.")

        student.assign_room(room.room_number)

    def checkout_student(self, student_id):
        student = self.find_student(student_id)

        if student is None:
            raise ValueError("Student ID was not found.")
        if not student.room_number:
            raise ValueError("This student does not currently have a room.")

        room = self.rooms.get(student.room_number)
        if room is not None:
            room.remove_student(student.person_id)

        student.leave_room()

    def remove_student(self, student_id):
        student = self.find_student(student_id)
        if student is None:
            raise ValueError("Student ID was not found.")

        if student.room_number:
            self.checkout_student(student_id)

        del self.students[student.person_id]

    def people(self):
        """Return students and wardens together for a polymorphism demonstration."""
        return list(self.students.values()) + list(self.wardens.values())

    def room_summary(self):
        return [
            {
                "room_number": room.room_number,
                "capacity": room.capacity,
                "occupied": len(room.student_ids),
                "available": room.available_beds,
                "student_ids": list(room.student_ids),
            }
            for room in self.rooms.values()
        ]

    def save(self):
        """Write all records to a JSON file."""
        data = {
            "students": [
                {
                    "id": s.person_id,
                    "name": s.name,
                    "grade": s.grade,
                    "phone": s.phone,
                    "room_number": s.room_number,
                }
                for s in self.students.values()
            ],
            "wardens": [
                {
                    "id": w.person_id,
                    "name": w.name,
                    "hostel_block": w.hostel_block,
                    "phone": w.phone,
                }
                for w in self.wardens.values()
            ],
            "rooms": [
                {
                    "room_number": r.room_number,
                    "capacity": r.capacity,
                    "student_ids": r.student_ids,
                }
                for r in self.rooms.values()
            ],
        }

        self.data_file.write_text(json.dumps(data, indent=4), encoding="utf-8")

    def load(self):
        """Read JSON data and rebuild Student, Warden and Room objects."""
        if not self.data_file.exists():
            return False

        data = json.loads(self.data_file.read_text(encoding="utf-8"))

        students = {
            item["id"]: Student(
                item["id"], item["name"], item["grade"],
                item.get("phone", ""), item.get("room_number")
            )
            for item in data.get("students", [])
        }

        wardens = {
            item["id"]: Warden(
                item["id"], item["name"], item["hostel_block"],
                item.get("phone", "")
            )
            for item in data.get("wardens", [])
        }

        rooms = {
            item["room_number"]: Room(
                item["room_number"], item["capacity"],
                item.get("student_ids", [])
            )
            for item in data.get("rooms", [])
        }

        self.students = students
        self.wardens = wardens
        self.rooms = rooms

        # Check that each student's room assignment matches the room record.
        for student in self.students.values():
            if student.room_number:
                room = self.rooms.get(student.room_number)
                if room is None or student.person_id not in room.student_ids:
                    student.leave_room()

        return True
