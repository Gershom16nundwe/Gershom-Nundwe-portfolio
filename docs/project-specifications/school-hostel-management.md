# School Hostel Management System — Project Specification

## Overview
A Python desktop application for organising student and warden records, hostel rooms and student room allocations.

## Main functions
- Register students with an ID, name, grade and phone number.
- Register wardens with an ID, name, hostel block and phone number.
- Add rooms with a defined capacity and track allocated student IDs.
- Allocate a registered student to an existing room when a bed is available.
- Check students out and release their room allocation.
- Display student, warden, room and available-bed summaries.
- Save and load records using a local JSON file.

## Design
The code is divided into four supplied Python modules: `member1_people.py` (`Person`, `Student`, `Warden`), `member2_room.py` (`Room`), `member3_hostel_manager.py` (`HostelManager`) and `member4_gui.py` (`HostelApp`, Tkinter interface).

## Validation rules
The manager checks that IDs and room numbers exist, IDs are not duplicated, students are not assigned more than one room, and rooms do not exceed their capacity.

## Technology and OOP
Python, Tkinter/ttk and JSON. The project demonstrates inheritance, encapsulation, method overriding, polymorphism and object composition.

## Limitations
The supplied code is a local desktop academic project. It does not provide a hosted multi-user service, authentication, role-based permissions or a remote database. The uploaded source archive contains four modules; no separate test suite was included in that archive.
