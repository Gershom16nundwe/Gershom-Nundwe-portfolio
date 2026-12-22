"""
MEMBER 4 — DESKTOP GUI
File: member4_gui.py

Responsibility:
- Create the Tkinter desktop window
- Display dashboard, forms and tables
- Connect user actions to HostelManager
- Start the application

AI assistance declaration:
ChatGPT (OpenAI) assisted with planning, drafting and explaining parts of this
code, including the Tkinter interface. The student owner must review, test and
understand every line submitted.

IMPORTANT:
Keep all four member files in the same folder.
Run this file: python member4_gui.py
"""

import tkinter as tk
from tkinter import ttk, messagebox

from member1_people import Student, Warden
from member2_room import Room
from member3_hostel_manager import HostelManager


class HostelApp(tk.Tk):
    BG = "#F3F6FA"
    NAVY = "#18324B"
    BLUE = "#246BCE"
    WHITE = "#FFFFFF"
    MUTED = "#667085"

    def __init__(self):
        super().__init__()
        self.title("School Hostel Management System")
        self.geometry("1180x760")
        self.minsize(980, 650)
        self.configure(bg=self.BG)

        self.manager = HostelManager()
        try:
            self.manager.load()
        except Exception as error:
            messagebox.showwarning("Saved data", f"Could not load saved records:\n{error}")

        self.setup_style()
        self.build_window()
        self.show_dashboard()

    def setup_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Treeview", rowheight=29, font=("Arial", 10))
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

    def build_window(self):
        header = tk.Frame(self, bg=self.NAVY, height=75)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="SCHOOL HOSTEL MANAGEMENT",
            bg=self.NAVY, fg="white", font=("Arial", 17, "bold")
        ).pack(side="left", padx=24, pady=20)

        body = tk.Frame(self, bg=self.BG)
        body.pack(fill="both", expand=True)

        sidebar = tk.Frame(body, bg="white", width=210)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar, text="MAIN MENU", bg="white", fg=self.MUTED,
            font=("Arial", 9, "bold")
        ).pack(anchor="w", padx=18, pady=(22, 12))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Students", self.show_students),
            ("Wardens", self.show_wardens),
            ("Rooms & Occupancy", self.show_rooms),
            ("Room Allocation", self.show_allocation),
        ]

        for label, command in navigation:
            tk.Button(
                sidebar, text=label, command=command, anchor="w",
                relief="flat", bg="white", fg=self.NAVY,
                activebackground="#EAF2FC", padx=18, pady=11,
                font=("Arial", 10), cursor="hand2"
            ).pack(fill="x", padx=7, pady=2)

        tk.Frame(sidebar, bg="#E7ECF2", height=1).pack(fill="x", padx=15, pady=12)
        tk.Button(
            sidebar, text="Save records", command=self.save_data,
            relief="flat", bg="white", fg=self.NAVY, anchor="w",
            padx=18, pady=10, cursor="hand2"
        ).pack(fill="x", padx=7)
        tk.Button(
            sidebar, text="Load records", command=self.load_data,
            relief="flat", bg="white", fg=self.NAVY, anchor="w",
            padx=18, pady=10, cursor="hand2"
        ).pack(fill="x", padx=7)

        tk.Label(
            sidebar,
            text="AI assistance: ChatGPT (OpenAI) supported code planning and development. The group reviewed and is responsible for the final code.",
            bg="white", fg="#7B8794", font=("Arial", 8),
            wraplength=175, justify="left"
        ).pack(side="bottom", padx=15, pady=16)

        self.content = tk.Frame(body, bg=self.BG)
        self.content.pack(side="left", fill="both", expand=True, padx=24, pady=20)

        self.status = tk.StringVar(value="Ready")
        tk.Label(
            self, textvariable=self.status, anchor="w",
            bg="#E9EEF4", fg=self.MUTED, padx=16, pady=7
        ).pack(fill="x")

    def clear_page(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle=""):
        tk.Label(
            self.content, text=title, bg=self.BG, fg=self.NAVY,
            font=("Arial", 21, "bold")
        ).pack(anchor="w")
        if subtitle:
            tk.Label(
                self.content, text=subtitle, bg=self.BG, fg=self.MUTED,
                font=("Arial", 10)
            ).pack(anchor="w", pady=(4, 15))

    def button(self, parent, text, command, primary=False):
        return tk.Button(
            parent, text=text, command=command,
            bg=self.BLUE if primary else "#E8EEF5",
            fg="white" if primary else self.NAVY,
            relief="flat", bd=0, padx=13, pady=8,
            font=("Arial", 9, "bold"), cursor="hand2"
        )

    def make_table(self, columns, headings, widths):
        frame = tk.Frame(self.content, bg="white", padx=10, pady=10)
        frame.pack(fill="both", expand=True, pady=(12, 0))
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col, title, width in zip(columns, headings, widths):
            tree.heading(col, text=title)
            tree.column(col, width=width, anchor="w")
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        return tree

    def show_dashboard(self):
        self.clear_page()
        self.heading("Dashboard", "Overview of the hostel.")

        total_capacity = sum(room.capacity for room in self.manager.rooms.values())
        occupied = sum(len(room.student_ids) for room in self.manager.rooms.values())
        stats = [
            ("Students", len(self.manager.students)),
            ("Wardens", len(self.manager.wardens)),
            ("Rooms", len(self.manager.rooms)),
            ("Available beds", total_capacity - occupied),
        ]

        cards = tk.Frame(self.content, bg=self.BG)
        cards.pack(fill="x", pady=10)
        for title, value in stats:
            card = tk.Frame(cards, bg="white", padx=18, pady=16,
                            highlightbackground="#DFE6EE", highlightthickness=1)
            card.pack(side="left", fill="both", expand=True, padx=5)
            tk.Label(card, text=title.upper(), bg="white", fg=self.MUTED,
                     font=("Arial", 9, "bold")).pack(anchor="w")
            tk.Label(card, text=str(value), bg="white", fg=self.NAVY,
                     font=("Arial", 24, "bold")).pack(anchor="w", pady=5)

        tk.Label(
            self.content, text="Quick actions", bg=self.BG, fg=self.NAVY,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", pady=(18, 8))

        actions = tk.Frame(self.content, bg=self.BG)
        actions.pack(anchor="w")
        self.button(actions, "Register student", self.student_form, True).pack(side="left", padx=4)
        self.button(actions, "Register warden", self.warden_form).pack(side="left", padx=4)
        self.button(actions, "Add room", self.room_form).pack(side="left", padx=4)

        tk.Label(
            self.content,
            text="Polymorphism demonstration: the system can call describe() on both students and wardens.",
            bg=self.BG, fg=self.MUTED, font=("Arial", 9)
        ).pack(anchor="w", pady=18)

    def show_students(self):
        self.clear_page()
        self.heading("Student Management", "Register, view, search and check out students.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x")
        search = tk.StringVar()
        tk.Entry(bar, textvariable=search, width=28).pack(side="left", ipady=6)
        tree = self.make_table(
            ("id", "name", "grade", "phone", "room"),
            ("Student ID", "Name", "Grade", "Phone", "Room"),
            (110, 180, 100, 140, 120)
        )

        def refresh(*_):
            tree.delete(*tree.get_children())
            term = search.get().lower().strip()
            for student in self.manager.students.values():
                values = (
                    student.person_id, student.name, student.grade,
                    student.phone, student.room_number or "Not allocated"
                )
                if not term or term in " ".join(map(str, values)).lower():
                    tree.insert("", "end", values=values)

        search.trace_add("write", refresh)
        self.button(bar, "Add student", self.student_form, True).pack(side="left", padx=8)
        self.button(bar, "Checkout selected",
                    lambda: self.checkout_selected(tree, refresh)).pack(side="left")
        refresh()

    def show_wardens(self):
        self.clear_page()
        self.heading("Warden Management", "Registered hostel wardens.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x")
        tree = self.make_table(
            ("id", "name", "block", "phone"),
            ("Warden ID", "Name", "Hostel block", "Phone"),
            (130, 200, 170, 150)
        )
        for warden in self.manager.wardens.values():
            tree.insert("", "end", values=(
                warden.person_id, warden.name, warden.hostel_block, warden.phone
            ))
        self.button(bar, "Register warden", self.warden_form, True).pack(side="left")

    def show_rooms(self):
        self.clear_page()
        self.heading("Rooms & Occupancy", "Check room capacity and available beds.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x")
        tree = self.make_table(
            ("room", "capacity", "occupied", "available", "students"),
            ("Room", "Capacity", "Occupied", "Available", "Student IDs"),
            (120, 100, 100, 100, 350)
        )
        for room in self.manager.rooms.values():
            tree.insert("", "end", values=(
                room.room_number, room.capacity, len(room.student_ids),
                room.available_beds, ", ".join(room.student_ids) or "—"
            ))
        self.button(bar, "Add room", self.room_form, True).pack(side="left")

    def show_allocation(self):
        self.clear_page()
        self.heading("Room Allocation", "Allocate a student to a room with an available bed.")
        panel = tk.Frame(self.content, bg="white", padx=20, pady=20)
        panel.pack(anchor="nw", fill="x")

        tk.Label(panel, text="Student", bg="white").grid(row=0, column=0, sticky="w", pady=8)
        student_var = tk.StringVar()
        student_options = [
            f"{s.person_id} | {s.name}" for s in self.manager.students.values()
            if not s.room_number
        ]
        student_box = ttk.Combobox(
            panel, textvariable=student_var, values=student_options,
            state="readonly", width=40
        )
        student_box.grid(row=0, column=1, padx=12, pady=8)

        tk.Label(panel, text="Room", bg="white").grid(row=1, column=0, sticky="w", pady=8)
        room_var = tk.StringVar()
        room_options = [
            f"{r.room_number} | {r.available_beds} bed(s) available"
            for r in self.manager.rooms.values() if r.available_beds > 0
        ]
        room_box = ttk.Combobox(
            panel, textvariable=room_var, values=room_options,
            state="readonly", width=40
        )
        room_box.grid(row=1, column=1, padx=12, pady=8)

        def allocate():
            if not student_var.get() or not room_var.get():
                messagebox.showwarning("Missing selection", "Select a student and a room.")
                return
            student_id = student_var.get().split(" | ")[0]
            room_number = room_var.get().split(" | ")[0]
            try:
                self.manager.allocate_room(student_id, room_number)
                self.manager.save()
                messagebox.showinfo("Success", "Student allocated successfully.")
                self.show_allocation()
            except Exception as error:
                messagebox.showerror("Allocation failed", str(error))

        self.button(panel, "Confirm allocation", allocate, True).grid(
            row=2, column=1, sticky="w", padx=12, pady=15
        )

    def open_form(self, title, fields, submit_label, save_function):
        window = tk.Toplevel(self)
        window.title(title)
        window.configure(bg="white")
        window.resizable(False, False)
        window.transient(self)
        window.grab_set()

        tk.Label(window, text=title, bg="white", fg=self.NAVY,
                 font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=18)
        form = tk.Frame(window, bg="white")
        form.pack(padx=20)
        entries = {}

        for row, (key, label) in enumerate(fields):
            tk.Label(form, text=label, bg="white").grid(
                row=row, column=0, sticky="w", pady=7
            )
            entry = tk.Entry(form, width=32)
            entry.grid(row=row, column=1, padx=12, pady=7, ipady=4)
            entries[key] = entry

        def submit():
            values = {key: entry.get().strip() for key, entry in entries.items()}
            if any(not value for value in values.values()):
                messagebox.showwarning("Missing information", "Complete all fields.", parent=window)
                return
            try:
                save_function(values)
                window.destroy()
            except Exception as error:
                messagebox.showerror("Could not save", str(error), parent=window)

        buttons = tk.Frame(window, bg="white")
        buttons.pack(fill="x", padx=20, pady=18)
        self.button(buttons, "Cancel", window.destroy).pack(side="right")
        self.button(buttons, submit_label, submit, True).pack(side="right", padx=8)

    def student_form(self):
        def save(values):
            student = Student(
                values["id"], values["name"], values["grade"], values["phone"]
            )
            self.manager.register_student(student)
            self.manager.save()
            self.show_students()
        self.open_form(
            "Register Student",
            [("id", "Student ID"), ("name", "Full name"),
             ("grade", "Grade / Form"), ("phone", "Phone number")],
            "Register", save
        )

    def warden_form(self):
        def save(values):
            warden = Warden(
                values["id"], values["name"], values["block"], values["phone"]
            )
            self.manager.register_warden(warden)
            self.manager.save()
            self.show_wardens()
        self.open_form(
            "Register Warden",
            [("id", "Warden ID"), ("name", "Full name"),
             ("block", "Hostel block"), ("phone", "Phone number")],
            "Register", save
        )

    def room_form(self):
        def save(values):
            try:
                capacity = int(values["capacity"])
            except ValueError:
                raise ValueError("Capacity must be a whole number.")
            self.manager.add_room(Room(values["room"], capacity))
            self.manager.save()
            self.show_rooms()
        self.open_form(
            "Add Hostel Room",
            [("room", "Room number"), ("capacity", "Bed capacity")],
            "Add room", save
        )

    def checkout_selected(self, tree, refresh):
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Select student", "Select a student row first.")
            return
        student_id = str(tree.item(selected[0], "values")[0])
        try:
            self.manager.checkout_student(student_id)
            self.manager.save()
            refresh()
            messagebox.showinfo("Checkout", "Student checked out successfully.")
        except Exception as error:
            messagebox.showerror("Checkout failed", str(error))

    def save_data(self):
        try:
            self.manager.save()
            self.status.set("Records saved")
            messagebox.showinfo("Saved", "Hostel records have been saved.")
        except Exception as error:
            messagebox.showerror("Save failed", str(error))

    def load_data(self):
        try:
            if self.manager.load():
                self.show_dashboard()
                self.status.set("Records loaded")
                messagebox.showinfo("Loaded", "Saved records have been loaded.")
            else:
                messagebox.showinfo("No data", "No saved data file was found.")
        except Exception as error:
            messagebox.showerror("Load failed", str(error))


if __name__ == "__main__":
    application = HostelApp()
    application.mainloop()
