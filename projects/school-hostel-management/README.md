# School Hostel Management System

A Python desktop application concept for organising hostel student and warden records, rooms, room allocations and occupancy.

## Technology
- Python
- Object-oriented programming (OOP)
- Tkinter / ttk desktop interface
- JSON file storage

## Features represented in the supplied source
- Register and search student records
- Register hostel wardens
- Add rooms and track capacity / available beds
- Allocate students to rooms and check students out
- View room occupancy and dashboard totals
- Save and load records in `hostel_data.json`
- Validate duplicate IDs, duplicate allocations and full rooms

## Project structure
The original four-member source files are preserved in `src/`:

- `member1_people.py` — `Person`, `Student` and `Warden` classes
- `member2_room.py` — `Room` class and capacity checks
- `member3_hostel_manager.py` — registration, allocation, checkout and JSON persistence
- `member4_gui.py` — Tkinter desktop interface

## Run locally
1. Install Python 3 (Tkinter is included with many standard Python distributions; some Linux installations require a separate Tkinter package).
2. Open a terminal in the `src` folder.
3. Run:

```bash
python member4_gui.py
```

The program stores records in `hostel_data.json` in its working directory.

## OOP concepts
- **Inheritance:** `Student` and `Warden` inherit shared details from `Person`.
- **Encapsulation:** classes keep related data and operations together.
- **Method overriding / polymorphism:** `Student` and `Warden` each implement `describe()`; the manager can return both through `people()`.
- **Composition:** `HostelManager` coordinates student, warden and room objects.

## Scope and notes
This is an academic group project and a local desktop application, not a deployed school information system. The supplied ZIP contains four Python source files; it does not include a separate automated test file or pre-populated data file. The source comments disclose AI assistance. Group members should retain accurate individual contribution records and be prepared to explain the code they worked on.
