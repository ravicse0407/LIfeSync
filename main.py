import customtkinter as ctk
import sqlite3
import datetime
from tkinter import messagebox


# ============================================================
# LIFE SYNC - DAILY LIFE MANAGEMENT SYSTEM
# ============================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ============================================================
# COLORS
# ============================================================

BG = "#0F1117"
SIDEBAR = "#141821"
CARD = "#1A1F2B"
CARD2 = "#202736"
BORDER = "#2C3445"

TEXT = "#F5F7FA"
MUTED = "#9AA4B2"

BLUE = "#3B82F6"
BLUE_HOVER = "#2563EB"

GREEN = "#22C55E"
GREEN_HOVER = "#16A34A"

RED = "#EF4444"
RED_HOVER = "#DC2626"

ORANGE = "#F59E0B"
PURPLE = "#8B5CF6"
CYAN = "#06B6D4"
PINK = "#EC4899"


# ============================================================
# MAIN WINDOW
# ============================================================

window = ctk.CTk()

window.title(
    "LifeSync - Daily Life Management System"
)

window.geometry(
    "1180x720"
)

window.minsize(
    1050,
    650
)

window.configure(
    fg_color=BG
)


# ============================================================
# DATABASE
# ============================================================

db = sqlite3.connect(
    "lifesync.db"
)

cursor = db.cursor()


# ============================================================
# CREATE DATABASE TABLES
# ============================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    priority TEXT DEFAULT 'Medium',
    done INTEGER DEFAULT 0
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT DEFAULT 'My Note',
    content TEXT DEFAULT '',
    created_at TEXT DEFAULT ''
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT DEFAULT 'Expense',
    category TEXT DEFAULT 'Other',
    amount REAL DEFAULT 0,
    date TEXT DEFAULT ''
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS exercises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    duration INTEGER DEFAULT 0
)
""")


db.commit()


# ============================================================
# DATA
# ============================================================

tasks = []
notes = []
expenses = []
exercises = []


# ============================================================
# LOAD DATA
# ============================================================

cursor.execute(
    "SELECT id, name, priority, done FROM tasks ORDER BY id DESC"
)

for row in cursor.fetchall():

    tasks.append({

        "id": row[0],

        "name": row[1],

        "priority": row[2],

        "done": bool(row[3])

    })


cursor.execute(
    """
    SELECT id, title, content, created_at
    FROM notes
    ORDER BY id DESC
    """
)

for row in cursor.fetchall():

    notes.append({

        "id": row[0],

        "title": row[1],

        "content": row[2],

        "created_at": row[3]

    })


cursor.execute(
    """
    SELECT id, name, category, amount, date
    FROM expenses
    ORDER BY id DESC
    """
)

for row in cursor.fetchall():

    expenses.append({

        "id": row[0],

        "name": row[1],

        "category": row[2],

        "amount": float(row[3]),

        "date": row[4]

    })


cursor.execute(
    """
    SELECT id, name, duration
    FROM exercises
    ORDER BY id DESC
    """
)

for row in cursor.fetchall():

    exercises.append({

        "id": row[0],

        "name": row[1],

        "duration": row[2]

    })


# ============================================================
# TIMER VARIABLES
# ============================================================

timer_seconds = 25 * 60

timer_total_seconds = 25 * 60

timer_running = False

timer_job = None

timer_half_notified = False


# ============================================================
# MAIN LAYOUT
# ============================================================

sidebar = ctk.CTkFrame(

    window,

    width=245,

    corner_radius=0,

    fg_color=SIDEBAR

)

sidebar.pack(

    side="left",

    fill="y"

)

sidebar.pack_propagate(False)


content = ctk.CTkFrame(

    window,

    corner_radius=0,

    fg_color=BG

)

content.pack(

    side="right",

    fill="both",

    expand=True

)


# ============================================================
# SIDEBAR
# ============================================================

brand_frame = ctk.CTkFrame(

    sidebar,

    fg_color="transparent"

)

brand_frame.pack(

    fill="x",

    padx=20,

    pady=(28, 20)

)


ctk.CTkLabel(

    brand_frame,

    text="✦",

    font=("Arial", 32, "bold"),

    text_color=BLUE

).pack(

    side="left",

    padx=(0, 8)

)


brand_text = ctk.CTkFrame(

    brand_frame,

    fg_color="transparent"

)

brand_text.pack(

    side="left"

)


ctk.CTkLabel(

    brand_text,

    text="LifeSync",

    font=("Arial", 24, "bold"),

    text_color=TEXT

).pack(

    anchor="w"

)


ctk.CTkLabel(

    brand_text,

    text="Daily Life Manager",

    font=("Arial", 11),

    text_color=MUTED

).pack(

    anchor="w"

)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

sidebar_buttons = []


def clear_content():

    for widget in content.winfo_children():

        widget.destroy()


def active_button(button):

    for item in sidebar_buttons:

        item.configure(

            fg_color=SIDEBAR,

            text_color=MUTED

        )

    button.configure(

        fg_color=BLUE,

        text_color="white"

    )


def create_nav_button(text, command):

    button = ctk.CTkButton(

        sidebar,

        text=text,

        width=205,

        height=44,

        corner_radius=10,

        fg_color=SIDEBAR,

        hover_color=CARD2,

        text_color=MUTED,

        anchor="w",

        font=("Arial", 14, "bold"),

        command=command

    )

    button.pack(

        padx=18,

        pady=4

    )

    sidebar_buttons.append(button)

    return button


def header(title, subtitle):

    frame = ctk.CTkFrame(

        content,

        fg_color="transparent"

    )

    frame.pack(

        fill="x",

        padx=35,

        pady=(28, 12)

    )


    ctk.CTkLabel(

        frame,

        text=title,

        font=("Arial", 30, "bold"),

        text_color=TEXT

    ).pack(

        anchor="w"

    )


    ctk.CTkLabel(

        frame,

        text=subtitle,

        font=("Arial", 14),

        text_color=MUTED

    ).pack(

        anchor="w",

        pady=(3, 0)

    )


def card(parent, height):

    frame = ctk.CTkFrame(

        parent,

        height=height,

        corner_radius=16,

        fg_color=CARD,

        border_width=1,

        border_color=BORDER

    )

    frame.pack_propagate(False)

    return frame


def navigate(function, button):

    function()

    active_button(button)


# ============================================================
# DASHBOARD
# ============================================================

def show_dashboard():

    clear_content()

    header(

        "Dashboard",

        "Your complete daily overview"

    )


    total_tasks = len(tasks)

    completed = sum(

        1

        for task in tasks

        if task["done"]

    )

    pending = (

        total_tasks

        - completed

    )


    total_expense = sum(

        item["amount"]

        for item in expenses

    )


    total_exercise = sum(

        item["duration"]

        for item in exercises

    )


    # --------------------------------------------------------
    # STAT CARDS
    # --------------------------------------------------------

    stats = ctk.CTkFrame(

        content,

        fg_color="transparent"

    )

    stats.pack(

        fill="x",

        padx=30,

        pady=5

    )


    data = [

        (
            "📋",
            "Total Tasks",
            str(total_tasks),
            BLUE
        ),

        (
            "✅",
            "Completed",
            str(completed),
            GREEN
        ),

        (
            "⏳",
            "Pending",
            str(pending),
            ORANGE
        ),

        (
            "💰",
            "Expenses",
            f"₹{total_expense:,.0f}",
            PINK
        )

    ]


    for i, item in enumerate(data):

        icon, title, value, color = item

        box = card(

            stats,

            120

        )

        box.grid(

            row=0,

            column=i,

            padx=7,

            sticky="ew"

        )

        stats.grid_columnconfigure(

            i,

            weight=1

        )


        ctk.CTkLabel(

            box,

            text=icon,

            font=("Arial", 23),

            text_color=color

        ).pack(

            anchor="w",

            padx=16,

            pady=(13, 0)

        )


        ctk.CTkLabel(

            box,

            text=title,

            font=("Arial", 13, "bold"),

            text_color=MUTED

        ).pack(

            anchor="w",

            padx=16

        )


        ctk.CTkLabel(

            box,

            text=value,

            font=("Arial", 24, "bold"),

            text_color=TEXT

        ).pack(

            anchor="w",

            padx=16

        )


    # --------------------------------------------------------
    # MIDDLE
    # --------------------------------------------------------

    middle = ctk.CTkFrame(

        content,

        fg_color="transparent"

    )

    middle.pack(

        fill="x",

        padx=30,

        pady=12

    )


    middle.grid_columnconfigure(

        0,

        weight=2

    )

    middle.grid_columnconfigure(

        1,

        weight=1

    )

    middle.grid_columnconfigure(

        2,

        weight=1

    )


    # --------------------------------------------------------
    # PROGRESS
    # --------------------------------------------------------

    progress_card = card(

        middle,

        175

    )

    progress_card.grid(

        row=0,

        column=0,

        padx=7,

        sticky="nsew"

    )


    ctk.CTkLabel(

        progress_card,

        text="📈 Task Progress",

        font=("Arial", 18, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(16, 4)

    )


    progress = (

        completed / total_tasks

        if total_tasks

        else 0

    )


    progress_bar = ctk.CTkProgressBar(

        progress_card,

        height=15,

        progress_color=GREEN

    )

    progress_bar.pack(

        fill="x",

        padx=20,

        pady=15

    )


    progress_bar.set(

        progress

    )


    ctk.CTkLabel(

        progress_card,

        text=f"{int(progress * 100)}% completed",

        font=("Arial", 14, "bold"),

        text_color=GREEN

    ).pack(

        anchor="w",

        padx=20

    )


    ctk.CTkLabel(

        progress_card,

        text=f"{completed} of {total_tasks} tasks completed",

        font=("Arial", 12),

        text_color=MUTED

    ).pack(

        anchor="w",

        padx=20

    )


    # --------------------------------------------------------
    # EXERCISE
    # --------------------------------------------------------

    exercise_card = card(

        middle,

        175

    )

    exercise_card.grid(

        row=0,

        column=1,

        padx=7,

        sticky="nsew"

    )


    ctk.CTkLabel(

        exercise_card,

        text="🏃 Exercise",

        font=("Arial", 18, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(16, 5)

    )


    ctk.CTkLabel(

        exercise_card,

        text=str(len(exercises)),

        font=("Arial", 32, "bold"),

        text_color=CYAN

    ).pack(

        anchor="w",

        padx=20

    )


    ctk.CTkLabel(

        exercise_card,

        text=f"Sessions • {total_exercise} minutes",

        font=("Arial", 12),

        text_color=MUTED

    ).pack(

        anchor="w",

        padx=20

    )


    # --------------------------------------------------------
    # TIMER
    # --------------------------------------------------------

    timer_card = card(

        middle,

        175

    )

    timer_card.grid(

        row=0,

        column=2,

        padx=7,

        sticky="nsew"

    )


    minutes = timer_seconds // 60

    seconds = timer_seconds % 60


    ctk.CTkLabel(

        timer_card,

        text="⏱ Study Timer",

        font=("Arial", 17, "bold")

    ).pack(

        anchor="w",

        padx=18,

        pady=(16, 6)

    )


    ctk.CTkLabel(

        timer_card,

        text=f"{minutes:02d}:{seconds:02d}",

        font=("Arial", 29, "bold"),

        text_color=PURPLE

    ).pack(

        anchor="w",

        padx=18

    )


    ctk.CTkButton(

        timer_card,

        text="Open Timer",

        width=150,

        height=34,

        corner_radius=9,

        fg_color=PURPLE,

        hover_color="#7C3AED",

        command=lambda: navigate(

            show_timer,

            timer_button

        )

    ).pack(

        anchor="w",

        padx=18,

        pady=9

    )


    # --------------------------------------------------------
    # WELCOME
    # --------------------------------------------------------

    welcome = card(

        content,

        105

    )

    welcome.pack(

        fill="x",

        padx=37,

        pady=(2, 20)

    )


    ctk.CTkLabel(

        welcome,

        text="✨ Welcome to LifeSync",

        font=("Arial", 21, "bold")

    ).pack(

        anchor="w",

        padx=22,

        pady=(15, 2)

    )


    ctk.CTkLabel(

        welcome,

        text=(
            "Plan your tasks • "
            "Track money • "
            "Stay active • "
            "Focus on studies"
        ),

        font=("Arial", 13),

        text_color=MUTED

    ).pack(

        anchor="w",

        padx=22

    )


# ============================================================
# TASK MANAGER
# ============================================================

def show_tasks():

    clear_content()

    header(

        "Task Manager",

        "Plan, complete and manage your daily tasks"

    )


    # --------------------------------------------------------
    # ADD TASK
    # --------------------------------------------------------

    add_box = card(

        content,

        135

    )

    add_box.pack(

        fill="x",

        padx=35,

        pady=5

    )


    task_entry = ctk.CTkEntry(

        add_box,

        width=420,

        height=40,

        corner_radius=10,

        placeholder_text="What do you need to do?"

    )

    task_entry.grid(

        row=0,

        column=0,

        padx=18,

        pady=(20, 10)

    )


    priority = ctk.CTkOptionMenu(

        add_box,

        width=140,

        height=40,

        corner_radius=10,

        values=[
            "Low",
            "Medium",
            "High"
        ]

    )

    priority.set(

        "Medium"

    )

    priority.grid(

        row=0,

        column=1,

        padx=8,

        pady=(20, 10)

    )


    status = ctk.CTkLabel(

        add_box,

        text="",

        font=("Arial", 12)

    )

    status.grid(

        row=1,

        column=0,

        columnspan=3,

        sticky="w",

        padx=18

    )


    # --------------------------------------------------------
    # TASK LIST
    # --------------------------------------------------------

    list_box = card(

        content,

        0

    )

    list_box.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=12

    )


    ctk.CTkLabel(

        list_box,

        text="Your Tasks",

        font=("Arial", 18, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(15, 5)

    )


    task_select = ctk.CTkOptionMenu(

        list_box,

        width=430,

        height=38,

        corner_radius=10,

        values=["No task"]

    )

    task_select.pack(

        anchor="w",

        padx=20,

        pady=6

    )


    task_text = ctk.CTkTextbox(

        list_box,

        corner_radius=10,

        font=("Arial", 13)

    )

    task_text.pack(

        fill="both",

        expand=True,

        padx=20,

        pady=7

    )


    buttons = ctk.CTkFrame(

        list_box,

        fg_color="transparent"

    )

    buttons.pack(

        pady=10

    )


    # --------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------

    def update_tasks():

        task_text.delete(

            "1.0",

            "end"

        )


        options = []


        if not tasks:

            task_text.insert(

                "end",

                "No tasks added yet.\n\n"
                "Add your first task above."

            )

            task_select.configure(

                values=["No task"]

            )

            task_select.set(

                "No task"

            )

            return


        for number, task in enumerate(

            tasks,

            1

        ):

            state = (

                "✓ Completed"

                if task["done"]

                else "○ Pending"

            )


            task_text.insert(

                "end",

                f"{number}. "
                f"{task['name']}\n"

                f"   Priority: "
                f"{task['priority']}  |  "
                f"{state}\n\n"

            )


            options.append(

                f"{number} - "
                f"{task['name']}"

            )


        task_select.configure(

            values=options

        )

        task_select.set(

            options[0]

        )


    # --------------------------------------------------------
    # ADD
    # --------------------------------------------------------

    def add_task():

        name = (

            task_entry

            .get()

            .strip()

        )


        if not name:

            status.configure(

                text="⚠ Enter a task name",

                text_color=ORANGE

            )

            return


        cursor.execute(

            """
            INSERT INTO tasks
            (name, priority, done)
            VALUES (?, ?, 0)
            """,

            (
                name,

                priority.get()

            )

        )


        db.commit()


        tasks.insert(

            0,

            {

                "id": cursor.lastrowid,

                "name": name,

                "priority": priority.get(),

                "done": False

            }

        )


        task_entry.delete(

            0,

            "end"

        )


        status.configure(

            text="✓ Task added successfully",

            text_color=GREEN

        )


        update_tasks()


    # --------------------------------------------------------
    # COMPLETE
    # --------------------------------------------------------

    def complete_task():

        selected = task_select.get()


        if selected == "No task":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        index = number - 1

        task = tasks[index]


        if task["done"]:

            status.configure(

                text="Task already completed",

                text_color=ORANGE

            )

            return


        task["done"] = True


        cursor.execute(

            """
            UPDATE tasks
            SET done=1
            WHERE id=?
            """,

            (task["id"],)

        )


        db.commit()


        status.configure(

            text="✓ Task completed",

            text_color=GREEN

        )


        update_tasks()


    # --------------------------------------------------------
    # DELETE
    # --------------------------------------------------------

    def delete_task():

        selected = task_select.get()


        if selected == "No task":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        index = number - 1

        task = tasks.pop(

            index

        )


        cursor.execute(

            """
            DELETE FROM tasks
            WHERE id=?
            """,

            (task["id"],)

        )


        db.commit()


        status.configure(

            text="✓ Task deleted",

            text_color=GREEN

        )


        update_tasks()


    # --------------------------------------------------------
    # BUTTONS
    # --------------------------------------------------------

    ctk.CTkButton(

        add_box,

        text="➕ Add Task",

        width=135,

        height=40,

        corner_radius=10,

        fg_color=BLUE,

        hover_color=BLUE_HOVER,

        command=add_task

    ).grid(

        row=0,

        column=2,

        padx=18,

        pady=(20, 10)

    )


    ctk.CTkButton(

        buttons,

        text="✓ Complete",

        width=140,

        height=38,

        corner_radius=10,

        fg_color=GREEN,

        hover_color=GREEN_HOVER,

        command=complete_task

    ).grid(

        row=0,

        column=0,

        padx=6

    )


    ctk.CTkButton(

        buttons,

        text="🗑 Delete",

        width=140,

        height=38,

        corner_radius=10,

        fg_color=RED,

        hover_color=RED_HOVER,

        command=delete_task

    ).grid(

        row=0,

        column=1,

        padx=6

    )


    update_tasks()


# ============================================================
# NOTES
# ============================================================

def show_notes():

    clear_content()

    header(

        "My Notes",

        "Create, edit and manage your personal notes"

    )


    # --------------------------------------------------------
    # ADD NOTE
    # --------------------------------------------------------

    add_box = card(

        content,

        160

    )

    add_box.pack(

        fill="x",

        padx=35,

        pady=5

    )


    ctk.CTkLabel(

        add_box,

        text="➕ Create New Note",

        font=("Arial", 18, "bold")

    ).grid(

        row=0,

        column=0,

        columnspan=3,

        sticky="w",

        padx=18,

        pady=(12, 8)

    )


    title_entry = ctk.CTkEntry(

        add_box,

        width=300,

        height=40,

        corner_radius=10,

        placeholder_text="Note title"

    )

    title_entry.grid(

        row=1,

        column=0,

        padx=8

    )


    note_entry = ctk.CTkEntry(

        add_box,

        width=430,

        height=40,

        corner_radius=10,

        placeholder_text="Write your note..."

    )

    note_entry.grid(

        row=1,

        column=1,

        padx=8

    )


    status = ctk.CTkLabel(

        add_box,

        text="",

        font=("Arial", 12)

    )

    status.grid(

        row=2,

        column=0,

        columnspan=3,

        sticky="w",

        padx=18,

        pady=5

    )


    # --------------------------------------------------------
    # NOTES LIST
    # --------------------------------------------------------

    list_box = card(

        content,

        0

    )

    list_box.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=12

    )


    ctk.CTkLabel(

        list_box,

        text="📚 My Notes",

        font=("Arial", 19, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(14, 6)

    )


    note_select = ctk.CTkOptionMenu(

        list_box,

        width=430,

        height=38,

        corner_radius=10,

        values=["No notes"]

    )

    note_select.pack(

        anchor="w",

        padx=20,

        pady=5

    )


    note_view = ctk.CTkTextbox(

        list_box,

        corner_radius=12,

        font=("Arial", 14)

    )

    note_view.pack(

        fill="both",

        expand=True,

        padx=20,

        pady=8

    )


    buttons = ctk.CTkFrame(

        list_box,

        fg_color="transparent"

    )

    buttons.pack(

        pady=10

    )


    # --------------------------------------------------------
    # SHOW NOTE
    # --------------------------------------------------------

    def show_selected_note(choice=None):

        if not notes:

            return


        selected = note_select.get()


        if selected == "No notes":

            return


        try:

            number = int(

                selected.split(

                    " - "

                )[0]

            )

            note = notes[number - 1]

        except (

            ValueError,

            IndexError

        ):

            return


        note_view.delete(

            "1.0",

            "end"

        )


        note_view.insert(

            "end",

            f"{note['title']}\n\n"

            f"{note['content']}\n\n"

            f"Created: "
            f"{note['created_at']}"

        )


    note_select.configure(

        command=show_selected_note

    )


    # --------------------------------------------------------
    # UPDATE NOTES
    # --------------------------------------------------------

    def update_notes():

        options = []


        for number, note in enumerate(

            notes,

            1

        ):

            options.append(

                f"{number} - "
                f"{note['title']}"

            )


        if not options:

            note_select.configure(

                values=["No notes"]

            )

            note_select.set(

                "No notes"

            )


            note_view.delete(

                "1.0",

                "end"

            )


            note_view.insert(

                "end",

                "No notes yet.\n\n"
                "Create your first note above."

            )


        else:

            note_select.configure(

                values=options

            )

            note_select.set(

                options[0]

            )


            show_selected_note()


    # --------------------------------------------------------
    # ADD NOTE
    # --------------------------------------------------------

    def add_note():

        title = (

            title_entry

            .get()

            .strip()

        )


        note_content = (

            note_entry

            .get()

            .strip()

        )


        if not title:

            status.configure(

                text="⚠ Enter note title",

                text_color=ORANGE

            )

            return


        if not note_content:

            status.configure(

                text="⚠ Enter note content",

                text_color=ORANGE

            )

            return


        created = (

            datetime.datetime.now()

            .strftime(

                "%d-%m-%Y %I:%M %p"

            )

        )


        cursor.execute(

            """
            INSERT INTO notes
            (title, content, created_at)
            VALUES (?, ?, ?)
            """,

            (
                title,

                note_content,

                created

            )

        )


        db.commit()


        notes.insert(

            0,

            {

                "id": cursor.lastrowid,

                "title": title,

                "content": note_content,

                "created_at": created

            }

        )


        title_entry.delete(

            0,

            "end"

        )


        note_entry.delete(

            0,

            "end"

        )


        status.configure(

            text="✓ Note added",

            text_color=GREEN

        )


        update_notes()


    # --------------------------------------------------------
    # EDIT NOTE
    # --------------------------------------------------------

    def edit_note():

        selected = note_select.get()


        if selected == "No notes":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        note = notes[number - 1]


        edit = ctk.CTkToplevel(

            window

        )


        edit.title(

            "Edit Note - LifeSync"

        )


        edit.geometry(

            "620x520"

        )


        edit.configure(

            fg_color=BG

        )


        edit.grab_set()


        ctk.CTkLabel(

            edit,

            text="✏ Edit Note",

            font=("Arial", 25, "bold")

        ).pack(

            pady=(25, 15)

        )


        edit_title = ctk.CTkEntry(

            edit,

            width=500,

            height=40,

            corner_radius=10

        )

        edit_title.pack(

            pady=8

        )


        edit_title.insert(

            0,

            note["title"]

        )


        edit_content = ctk.CTkTextbox(

            edit,

            width=500,

            height=270,

            corner_radius=10,

            font=("Arial", 14)

        )

        edit_content.pack(

            pady=10

        )


        edit_content.insert(

            "1.0",

            note["content"]

        )


        def save_edit():

            new_title = (

                edit_title

                .get()

                .strip()

            )


            new_content = (

                edit_content

                .get(

                    "1.0",

                    "end-1c"

                )

                .strip()

            )


            if not new_title or not new_content:

                messagebox.showwarning(

                    "LifeSync",

                    "Title and content cannot be empty."

                )

                return


            cursor.execute(

                """
                UPDATE notes
                SET title=?, content=?
                WHERE id=?
                """,

                (
                    new_title,

                    new_content,

                    note["id"]

                )

            )


            db.commit()


            note["title"] = new_title

            note["content"] = new_content


            edit.destroy()


            status.configure(

                text="✓ Note updated",

                text_color=GREEN

            )


            update_notes()


        ctk.CTkButton(

            edit,

            text="💾 Save Changes",

            width=180,

            height=40,

            corner_radius=10,

            fg_color=BLUE,

            hover_color=BLUE_HOVER,

            command=save_edit

        ).pack(

            pady=12

        )


    # --------------------------------------------------------
    # DELETE NOTE
    # --------------------------------------------------------

    def delete_note():

        selected = note_select.get()


        if selected == "No notes":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        note = notes[number - 1]


        confirm = messagebox.askyesno(

            "Delete Note",

            f"Delete '{note['title']}'?"

        )


        if not confirm:

            return


        cursor.execute(

            "DELETE FROM notes WHERE id=?",

            (note["id"],)

        )


        db.commit()


        notes.pop(

            number - 1

        )


        status.configure(

            text="✓ Note deleted",

            text_color=GREEN

        )


        update_notes()


    # --------------------------------------------------------
    # BUTTONS
    # --------------------------------------------------------

    ctk.CTkButton(

        add_box,

        text="➕ Add Note",

        width=135,

        height=40,

        corner_radius=10,

        fg_color=BLUE,

        hover_color=BLUE_HOVER,

        command=add_note

    ).grid(

        row=1,

        column=2,

        padx=15

    )


    ctk.CTkButton(

        buttons,

        text="✏ Edit Note",

        width=145,

        height=38,

        corner_radius=10,

        fg_color=PURPLE,

        hover_color="#7C3AED",

        command=edit_note

    ).grid(

        row=0,

        column=0,

        padx=6

    )


    ctk.CTkButton(

        buttons,

        text="🗑 Delete Note",

        width=145,

        height=38,

        corner_radius=10,

        fg_color=RED,

        hover_color=RED_HOVER,

        command=delete_note

    ).grid(

        row=0,

        column=1,

        padx=6

    )


    update_notes()


# ============================================================
# EXPENSE TRACKER
# ============================================================

def show_expense():

    clear_content()

    header(

        "Expense Tracker",

        "Track your spending and manage your money"

    )


    total = sum(

        item["amount"]

        for item in expenses

    )


    today = datetime.date.today().strftime(

        "%d-%m-%Y"

    )


    today_total = sum(

        item["amount"]

        for item in expenses

        if item["date"] == today

    )


    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    summary = ctk.CTkFrame(

        content,

        fg_color="transparent"

    )

    summary.pack(

        fill="x",

        padx=30

    )


    summary_labels = []


    data = [

        (
            "💰",
            "Total Spending",
            f"₹{total:,.2f}",
            PINK
        ),

        (
            "📅",
            "Today",
            f"₹{today_total:,.2f}",
            BLUE
        ),

        (
            "🧾",
            "Transactions",
            str(len(expenses)),
            ORANGE
        )

    ]


    for i, item in enumerate(data):

        icon, title, value, color = item

        box = card(

            summary,

            105

        )


        box.grid(

            row=0,

            column=i,

            padx=7,

            sticky="ew"

        )


        summary.grid_columnconfigure(

            i,

            weight=1

        )


        ctk.CTkLabel(

            box,

            text=icon,

            font=("Arial", 22),

            text_color=color

        ).pack(

            anchor="w",

            padx=17,

            pady=(11, 0)

        )


        ctk.CTkLabel(

            box,

            text=title,

            font=("Arial", 12, "bold"),

            text_color=MUTED

        ).pack(

            anchor="w",

            padx=17

        )


        label = ctk.CTkLabel(

            box,

            text=value,

            font=("Arial", 21, "bold")

        )


        label.pack(

            anchor="w",

            padx=17

        )


        summary_labels.append(

            label

        )


    # --------------------------------------------------------
    # ADD EXPENSE
    # --------------------------------------------------------

    add_box = card(

        content,

        145

    )


    add_box.pack(

        fill="x",

        padx=35,

        pady=10

    )


    ctk.CTkLabel(

        add_box,

        text="➕ Add New Expense",

        font=("Arial", 18, "bold")

    ).grid(

        row=0,

        column=0,

        columnspan=5,

        sticky="w",

        padx=18,

        pady=(12, 8)

    )


    name_entry = ctk.CTkEntry(

        add_box,

        width=180,

        height=38,

        corner_radius=9,

        placeholder_text="Expense name"

    )

    name_entry.grid(

        row=1,

        column=0,

        padx=7

    )


    category = ctk.CTkOptionMenu(

        add_box,

        width=150,

        height=38,

        corner_radius=9,

        values=[

            "Food",

            "Travel",

            "Shopping",

            "Education",

            "Entertainment",

            "Health",

            "Bills",

            "Other"

        ]

    )


    category.set(

        "Food"

    )


    category.grid(

        row=1,

        column=1,

        padx=7

    )


    amount_entry = ctk.CTkEntry(

        add_box,

        width=140,

        height=38,

        corner_radius=9,

        placeholder_text="Amount ₹"

    )


    amount_entry.grid(

        row=1,

        column=2,

        padx=7

    )


    date_entry = ctk.CTkEntry(

        add_box,

        width=135,

        height=38,

        corner_radius=9,

        placeholder_text="DD-MM-YYYY"

    )


    date_entry.insert(

        0,

        today

    )


    date_entry.grid(

        row=1,

        column=3,

        padx=7

    )


    status = ctk.CTkLabel(

        add_box,

        text="",

        font=("Arial", 12)

    )


    status.grid(

        row=2,

        column=0,

        columnspan=5,

        sticky="w",

        padx=18,

        pady=7

    )


    # --------------------------------------------------------
    # EXPENSE LIST
    # --------------------------------------------------------

    list_box = card(

        content,

        0

    )


    list_box.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=(0, 15)

    )


    ctk.CTkLabel(

        list_box,

        text="Recent Expenses",

        font=("Arial", 18, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(12, 5)

    )


    expense_select = ctk.CTkOptionMenu(

        list_box,

        width=430,

        height=36,

        corner_radius=9,

        values=["No expense"]

    )


    expense_select.pack(

        anchor="w",

        padx=20,

        pady=5

    )


    expense_text = ctk.CTkTextbox(

        list_box,

        corner_radius=10,

        font=("Arial", 12)

    )


    expense_text.pack(

        fill="both",

        expand=True,

        padx=20,

        pady=5

    )


    # --------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------

    def update_expenses():

        expense_text.delete(

            "1.0",

            "end"

        )


        options = []


        total_now = sum(

            item["amount"]

            for item in expenses

        )


        today_now = sum(

            item["amount"]

            for item in expenses

            if item["date"] == today

        )


        if not expenses:

            expense_text.insert(

                "end",

                "No expenses added yet."

            )


            expense_select.configure(

                values=["No expense"]

            )


            expense_select.set(

                "No expense"

            )


        else:

            for number, item in enumerate(

                expenses,

                1

            ):

                options.append(

                    f"{number} - "
                    f"{item['name']} "
                    f"(₹{item['amount']:.2f})"

                )


                expense_text.insert(

                    "end",

                    f"{number}. "
                    f"{item['name']}\n"

                    f"   Category: "
                    f"{item['category']}  |  "

                    f"Amount: "
                    f"₹{item['amount']:.2f}  |  "

                    f"Date: "
                    f"{item['date']}\n\n"

                )


            expense_select.configure(

                values=options

            )


            expense_select.set(

                options[0]

            )


        summary_labels[0].configure(

            text=f"₹{total_now:,.2f}"

        )


        summary_labels[1].configure(

            text=f"₹{today_now:,.2f}"

        )


        summary_labels[2].configure(

            text=str(len(expenses))

        )


    # --------------------------------------------------------
    # ADD
    # --------------------------------------------------------

    def add_expense():

        name = (

            name_entry

            .get()

            .strip()

        )


        amount_text = (

            amount_entry

            .get()

            .strip()

        )


        expense_date = (

            date_entry

            .get()

            .strip()

        )


        if not name:

            status.configure(

                text="⚠ Enter expense name",

                text_color=ORANGE

            )

            return


        try:

            amount = float(

                amount_text

            )

            if amount <= 0:

                raise ValueError

        except ValueError:

            status.configure(

                text="⚠ Enter a valid amount",

                text_color=ORANGE

            )

            return


        cursor.execute(

            """
            INSERT INTO expenses
            (name, category, amount, date)
            VALUES (?, ?, ?, ?)
            """,

            (
                name,

                category.get(),

                amount,

                expense_date

            )

        )


        db.commit()


        expenses.insert(

            0,

            {

                "id": cursor.lastrowid,

                "name": name,

                "category": category.get(),

                "amount": amount,

                "date": expense_date

            }

        )


        name_entry.delete(

            0,

            "end"

        )


        amount_entry.delete(

            0,

            "end"

        )


        status.configure(

            text="✓ Expense added",

            text_color=GREEN

        )


        update_expenses()


    # --------------------------------------------------------
    # DELETE
    # --------------------------------------------------------

    def delete_expense():

        selected = expense_select.get()


        if selected == "No expense":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        index = number - 1


        expense = expenses.pop(

            index

        )


        cursor.execute(

            "DELETE FROM expenses WHERE id=?",

            (expense["id"],)

        )


        db.commit()


        status.configure(

            text="✓ Expense deleted",

            text_color=GREEN

        )


        update_expenses()


    # --------------------------------------------------------
    # BUTTONS
    # --------------------------------------------------------

    ctk.CTkButton(

        add_box,

        text="➕ Add Expense",

        width=140,

        height=38,

        corner_radius=9,

        fg_color=PINK,

        hover_color="#DB2777",

        command=add_expense

    ).grid(

        row=1,

        column=4,

        padx=8

    )


    ctk.CTkButton(

        list_box,

        text="🗑 Delete Selected",

        width=165,

        height=36,

        corner_radius=9,

        fg_color=RED,

        hover_color=RED_HOVER,

        command=delete_expense

    ).pack(

        pady=8

    )


    update_expenses()


# ============================================================
# EXERCISE TRACKER
# ============================================================

def show_exercise():

    clear_content()

    header(

        "Exercise Tracker",

        "Stay active and track your workout sessions"

    )


    total_minutes = sum(

        item["duration"]

        for item in exercises

    )


    # --------------------------------------------------------
    # STATS
    # --------------------------------------------------------

    stats = ctk.CTkFrame(

        content,

        fg_color="transparent"

    )


    stats.pack(

        fill="x",

        padx=30

    )


    data = [

        (
            "🏃",
            "Sessions",
            str(len(exercises)),
            CYAN
        ),

        (
            "⏱",
            "Total Minutes",
            str(total_minutes),
            PURPLE
        ),

        (
            "🔥",
            "Activity",
            "Active",
            ORANGE
        )

    ]


    for i, item in enumerate(data):

        icon, title, value, color = item

        box = card(

            stats,

            100

        )


        box.grid(

            row=0,

            column=i,

            padx=7,

            sticky="ew"

        )


        stats.grid_columnconfigure(

            i,

            weight=1

        )


        ctk.CTkLabel(

            box,

            text=icon,

            font=("Arial", 22),

            text_color=color

        ).pack(

            anchor="w",

            padx=17,

            pady=(11, 0)

        )


        ctk.CTkLabel(

            box,

            text=title,

            font=("Arial", 12, "bold"),

            text_color=MUTED

        ).pack(

            anchor="w",

            padx=17

        )


        ctk.CTkLabel(

            box,

            text=value,

            font=("Arial", 20, "bold")

        ).pack(

            anchor="w",

            padx=17

        )


    # --------------------------------------------------------
    # ADD EXERCISE
    # --------------------------------------------------------

    add_box = card(

        content,

        125

    )


    add_box.pack(

        fill="x",

        padx=35,

        pady=10

    )


    ctk.CTkLabel(

        add_box,

        text="➕ Add Workout",

        font=("Arial", 18, "bold")

    ).grid(

        row=0,

        column=0,

        columnspan=3,

        sticky="w",

        padx=18,

        pady=(12, 8)

    )


    exercise_entry = ctk.CTkEntry(

        add_box,

        width=270,

        height=38,

        corner_radius=9,

        placeholder_text="Exercise name"

    )


    exercise_entry.grid(

        row=1,

        column=0,

        padx=8

    )


    duration_entry = ctk.CTkEntry(

        add_box,

        width=180,

        height=38,

        corner_radius=9,

        placeholder_text="Minutes"

    )


    duration_entry.grid(

        row=1,

        column=1,

        padx=8

    )


    status = ctk.CTkLabel(

        add_box,

        text="",

        font=("Arial", 12)

    )


    status.grid(

        row=2,

        column=0,

        columnspan=3,

        sticky="w",

        padx=18,

        pady=5

    )


    # --------------------------------------------------------
    # LIST
    # --------------------------------------------------------

    list_box = card(

        content,

        0

    )


    list_box.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=(0, 15)

    )


    ctk.CTkLabel(

        list_box,

        text="Workout History",

        font=("Arial", 18, "bold")

    ).pack(

        anchor="w",

        padx=20,

        pady=(12, 5)

    )


    exercise_select = ctk.CTkOptionMenu(

        list_box,

        width=400,

        height=36,

        corner_radius=9,

        values=["No exercise"]

    )


    exercise_select.pack(

        anchor="w",

        padx=20,

        pady=5

    )


    exercise_text = ctk.CTkTextbox(

        list_box,

        corner_radius=10,

        font=("Arial", 13)

    )


    exercise_text.pack(

        fill="both",

        expand=True,

        padx=20,

        pady=5

    )


    def update_exercises():

        exercise_text.delete(

            "1.0",

            "end"

        )


        options = []


        if not exercises:

            exercise_text.insert(

                "end",

                "No workout sessions yet."

            )


            exercise_select.configure(

                values=["No exercise"]

            )


            exercise_select.set(

                "No exercise"

            )


        else:

            for number, item in enumerate(

                exercises,

                1

            ):

                options.append(

                    f"{number} - "
                    f"{item['name']}"

                )


                exercise_text.insert(

                    "end",

                    f"{number}. "
                    f"{item['name']}  |  "
                    f"{item['duration']} minutes\n"

                )


            exercise_select.configure(

                values=options

            )


            exercise_select.set(

                options[0]

            )


    def add_exercise():

        name = (

            exercise_entry

            .get()

            .strip()

        )


        duration_text = (

            duration_entry

            .get()

            .strip()

        )


        if not name:

            status.configure(

                text="⚠ Enter exercise name",

                text_color=ORANGE

            )

            return


        try:

            duration = int(

                duration_text

            )

            if duration <= 0:

                raise ValueError

        except ValueError:

            status.configure(

                text="⚠ Enter valid minutes",

                text_color=ORANGE

            )

            return


        cursor.execute(

            """
            INSERT INTO exercises
            (name, duration)
            VALUES (?, ?)
            """,

            (
                name,

                duration

            )

        )


        db.commit()


        exercises.insert(

            0,

            {

                "id": cursor.lastrowid,

                "name": name,

                "duration": duration

            }

        )


        exercise_entry.delete(

            0,

            "end"

        )


        duration_entry.delete(

            0,

            "end"

        )


        status.configure(

            text="✓ Workout added",

            text_color=GREEN

        )


        update_exercises()


    def delete_exercise():

        selected = exercise_select.get()


        if selected == "No exercise":

            return


        number = int(

            selected.split(

                " - "

            )[0]

        )


        index = number - 1

        exercise = exercises.pop(

            index

        )


        cursor.execute(

            "DELETE FROM exercises WHERE id=?",

            (exercise["id"],)

        )


        db.commit()


        status.configure(

            text="✓ Workout deleted",

            text_color=GREEN

        )


        update_exercises()


    ctk.CTkButton(

        add_box,

        text="➕ Add Workout",

        width=145,

        height=38,

        corner_radius=9,

        fg_color=CYAN,

        hover_color="#0891B2",

        command=add_exercise

    ).grid(

        row=1,

        column=2,

        padx=10

    )


    ctk.CTkButton(

        list_box,

        text="🗑 Delete Selected",

        width=165,

        height=36,

        corner_radius=9,

        fg_color=RED,

        hover_color=RED_HOVER,

        command=delete_exercise

    ).pack(

        pady=8

    )


    update_exercises()


# ============================================================
# STUDY TIMER
# ============================================================

def show_timer():

    global timer_seconds

    global timer_total_seconds

    global timer_running

    global timer_job

    global timer_half_notified


    clear_content()


    header(

        "Study Timer",

        "Focus better with flexible study sessions"

    )


    timer_card = card(

        content,

        0

    )


    timer_card.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=5

    )


    ctk.CTkLabel(

        timer_card,

        text="🎯 Focus Session",

        font=("Arial", 20, "bold")

    ).pack(

        pady=(22, 10)

    )


    # --------------------------------------------------------
    # PRESET MENU
    # --------------------------------------------------------

    timer_menu = ctk.CTkOptionMenu(

        timer_card,

        width=220,

        height=40,

        corner_radius=10,

        values=[

            "25 Minutes",

            "30 Minutes",

            "45 Minutes",

            "60 Minutes",

            "90 Minutes",

            "Custom"

        ]

    )


    timer_menu.set(

        "25 Minutes"

    )


    timer_menu.pack(

        pady=8

    )


    custom_entry = ctk.CTkEntry(

        timer_card,

        width=220,

        height=38,

        corner_radius=9,

        placeholder_text="Custom minutes"

    )


    # --------------------------------------------------------
    # TIMER LABEL
    # --------------------------------------------------------

    timer_label = ctk.CTkLabel(

        timer_card,

        text="25:00",

        font=("Arial", 78, "bold"),

        text_color=PURPLE

    )


    timer_label.pack(

        pady=14

    )


    status = ctk.CTkLabel(

        timer_card,

        text="Ready to focus",

        font=("Arial", 14),

        text_color=MUTED

    )


    status.pack(

        pady=3

    )


    # --------------------------------------------------------
    # STOP AFTER
    # --------------------------------------------------------

    def stop_timer_job():

        global timer_job

        if timer_job is not None:

            try:

                window.after_cancel(

                    timer_job

                )

            except Exception:

                pass

            timer_job = None


    # --------------------------------------------------------
    # DISPLAY
    # --------------------------------------------------------

    def update_display():

        minutes = timer_seconds // 60

        seconds = timer_seconds % 60


        timer_label.configure(

            text=f"{minutes:02d}:{seconds:02d}"

        )


    def show_half_time_popup():

        try:

            popup = ctk.CTkToplevel(window)

            popup.title("Half Time Alert ⏳")

            popup.geometry("420x240")

            popup.resizable(False, False)

            popup.configure(fg_color=BG)

            popup.attributes("-topmost", True)


            try:

                popup.update_idletasks()

                win_x = window.winfo_x()

                win_y = window.winfo_y()

                win_w = window.winfo_width()

                win_h = window.winfo_height()

                pop_w = 420

                pop_h = 240

                x = win_x + (win_w - pop_w) // 2

                y = win_y + (win_h - pop_h) // 2

                popup.geometry(f"{pop_w}x{pop_h}+{max(0, x)}+{max(0, y)}")

            except Exception:

                pass


            card_frame = ctk.CTkFrame(

                popup,

                fg_color=CARD,

                corner_radius=12,

                border_width=1,

                border_color=BORDER,

            )

            card_frame.pack(

                fill="both",

                expand=True,

                padx=15,

                pady=15,

            )


            ctk.CTkLabel(

                card_frame,

                text="⏳ Half Time Complete!",

                font=("Arial", 18, "bold"),

                text_color=ORANGE,

            ).pack(

                pady=(18, 6)

            )


            total_m = timer_total_seconds // 60

            msg = (

                f"Half time reached!\n"

                f"You have completed half of your {total_m}-minute study session.\n"

                f"Keep up the great focus!"

            ) if total_m > 0 else (

                f"Half time reached!\n"

                f"You have completed half of your study session.\n"

                f"Keep up the great focus!"

            )


            ctk.CTkLabel(

                card_frame,

                text=msg,

                font=("Arial", 13),

                text_color=TEXT,

                justify="center",

            ).pack(

                pady=8

            )


            ctk.CTkButton(

                card_frame,

                text="Keep Going 🚀",

                width=140,

                height=34,

                corner_radius=8,

                fg_color=PURPLE,

                hover_color="#7C3AED",

                font=("Arial", 13, "bold"),

                command=popup.destroy,

            ).pack(

                pady=(8, 14)

            )


            popup.lift()

            popup.focus()

        except Exception:

            pass


    # --------------------------------------------------------
    # TIMER LOOP
    # --------------------------------------------------------

    def tick():

        global timer_seconds

        global timer_total_seconds

        global timer_running

        global timer_job

        global timer_half_notified


        if (

            timer_running

            and timer_seconds > 0

        ):

            timer_seconds -= 1


            update_display()


            half_time = timer_total_seconds // 2

            if (

                timer_seconds == half_time

                and not timer_half_notified

                and timer_total_seconds > 1

            ):

                timer_half_notified = True

                try:

                    import winsound

                    winsound.MessageBeep(winsound.MB_ICONASTERISK)

                except Exception:

                    try:

                        window.bell()

                    except Exception:

                        pass

                try:

                    status.configure(

                        text="⏳ Halfway there! Keep going!",

                        text_color=ORANGE

                    )

                except Exception:

                    pass

                show_half_time_popup()


            if timer_running and timer_seconds > 0:

                timer_job = window.after(

                    1000,

                    tick

                )

            elif timer_seconds <= 0:

                timer_running = False

                timer_job = None

                try:

                    timer_label.configure(

                        text="00:00"

                    )

                except Exception:

                    pass

                try:

                    status.configure(

                        text="🎉 Time's Up! Great work!",

                        text_color=GREEN

                    )

                except Exception:

                    pass

                try:

                    import winsound

                    winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)

                except Exception:

                    try:

                        window.bell()

                    except Exception:

                        pass

                messagebox.showinfo(

                    "Time's Up! 🎉",

                    "Congratulations! Your study session is complete. Great job!"

                )


        elif timer_seconds <= 0:

            timer_running = False

            timer_job = None

            try:

                timer_label.configure(

                    text="00:00"

                )

            except Exception:

                pass

            try:

                status.configure(

                    text="🎉 Time's Up! Great work!",

                    text_color=GREEN

                )

            except Exception:

                pass

            try:

                import winsound

                winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)

            except Exception:

                try:

                    window.bell()

                except Exception:

                    pass

            messagebox.showinfo(

                "Time's Up! 🎉",

                "Congratulations! Your study session is complete. Great job!"

            )


    # --------------------------------------------------------
    # PRESET
    # --------------------------------------------------------

    def select_timer(choice):

        global timer_seconds

        global timer_total_seconds

        global timer_running

        global timer_half_notified


        if timer_running:

            status.configure(

                text=(
                    "Pause the timer "
                    "before changing time"
                ),

                text_color=ORANGE

            )

            return


        if choice == "Custom":

            custom_entry.pack(

                pady=5

            )


            status.configure(

                text="Enter custom minutes",

                text_color=MUTED

            )


            return


        custom_entry.pack_forget()


        minutes = int(

            choice.split()[0]

        )


        timer_total_seconds = (

            minutes * 60

        )


        timer_seconds = timer_total_seconds


        timer_half_notified = False


        update_display()


        status.configure(

            text=f"{minutes}-minute session ready",

            text_color=MUTED

        )


    timer_menu.configure(

        command=select_timer

    )


    # --------------------------------------------------------
    # CUSTOM
    # --------------------------------------------------------

    def set_custom():

        global timer_seconds

        global timer_total_seconds

        global timer_running

        global timer_half_notified


        if timer_running:

            return


        try:

            minutes = int(

                custom_entry

                .get()

                .strip()

            )


            if minutes <= 0:

                raise ValueError


        except ValueError:

            status.configure(

                text="⚠ Enter valid minutes",

                text_color=ORANGE

            )

            return


        timer_total_seconds = (

            minutes * 60

        )


        timer_seconds = timer_total_seconds


        timer_half_notified = False


        update_display()


        status.configure(

            text="Custom session ready",

            text_color=MUTED

        )


    # --------------------------------------------------------
    # START
    # --------------------------------------------------------

    def start_timer():

        global timer_running

        global timer_half_notified


        if timer_seconds <= 0:

            status.configure(

                text="Set timer first",

                text_color=ORANGE

            )

            return


        if not timer_running:

            timer_running = True

            if timer_seconds == timer_total_seconds:

                timer_half_notified = False


            status.configure(

                text="📚 Study session running...",

                text_color=GREEN

            )


            tick()


    # --------------------------------------------------------
    # PAUSE
    # --------------------------------------------------------

    def pause_timer():

        global timer_running


        timer_running = False


        stop_timer_job()


        status.configure(

            text="⏸ Timer paused",

            text_color=ORANGE

        )


    # --------------------------------------------------------
    # RESET
    # --------------------------------------------------------

    def reset_timer():

        global timer_seconds

        global timer_total_seconds

        global timer_running

        global timer_half_notified


        timer_running = False


        stop_timer_job()


        choice = timer_menu.get()


        if choice == "Custom":

            try:

                minutes = int(

                    custom_entry

                    .get()

                    .strip()

                )


                if minutes <= 0:

                    raise ValueError


            except ValueError:

                minutes = 25


        else:

            minutes = int(

                choice.split()[0]

            )


        timer_total_seconds = (

            minutes * 60

        )


        timer_seconds = timer_total_seconds


        timer_half_notified = False


        update_display()


        status.configure(

            text="Ready to focus",

            text_color=MUTED

        )


    # --------------------------------------------------------
    # BUTTON FOR CUSTOM
    # --------------------------------------------------------

    ctk.CTkButton(

        timer_card,

        text="Set Custom Time",

        width=170,

        height=36,

        corner_radius=9,

        fg_color=CARD2,

        hover_color=BORDER,

        command=set_custom

    ).pack(

        pady=4

    )


    # --------------------------------------------------------
    # TIMER BUTTONS
    # --------------------------------------------------------

    timer_buttons = ctk.CTkFrame(

        timer_card,

        fg_color="transparent"

    )


    timer_buttons.pack(

        pady=18

    )


    # START BUTTON
    ctk.CTkButton(

        timer_buttons,

        text="▶ Start",

        width=125,

        height=42,

        corner_radius=10,

        fg_color=GREEN,

        hover_color=GREEN_HOVER,

        command=start_timer

    ).grid(

        row=0,

        column=0,

        padx=7

    )


    # PAUSE BUTTON
    ctk.CTkButton(

        timer_buttons,

        text="⏸ Pause",

        width=125,

        height=42,

        corner_radius=10,

        fg_color=ORANGE,

        hover_color="#D97706",

        command=pause_timer

    ).grid(

        row=0,

        column=1,

        padx=7

    )


    # RESET BUTTON
    ctk.CTkButton(

        timer_buttons,

        text="↻ Reset",

        width=125,

        height=42,

        corner_radius=10,

        fg_color=BLUE,

        hover_color=BLUE_HOVER,

        command=reset_timer

    ).grid(

        row=0,

        column=2,

        padx=7

    )


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

dashboard_button = None
tasks_button = None
notes_button = None
expense_button = None
exercise_button = None
timer_button = None


dashboard_button = create_nav_button(

    "⌂   Dashboard",

    lambda: navigate(

        show_dashboard,

        dashboard_button

    )

)


tasks_button = create_nav_button(

    "✓   Tasks",

    lambda: navigate(

        show_tasks,

        tasks_button

    )

)


notes_button = create_nav_button(

    "✎   Notes",

    lambda: navigate(

        show_notes,

        notes_button

    )

)


expense_button = create_nav_button(

    "₹   Expenses",

    lambda: navigate(

        show_expense,

        expense_button

    )

)


exercise_button = create_nav_button(

    "♥   Exercise",

    lambda: navigate(

        show_exercise,

        exercise_button

    )

)


timer_button = create_nav_button(

    "⏱   Study Timer",

    lambda: navigate(

        show_timer,

        timer_button

    )

)


# ============================================================
# SEPARATOR
# ============================================================

ctk.CTkFrame(

    sidebar,

    height=1,

    fg_color=BORDER

).pack(

    fill="x",

    padx=20,

    pady=18

)


# ============================================================
# EXIT
# ============================================================

def close_app():

    global timer_running

    global timer_job


    timer_running = False


    if timer_job is not None:

        try:

            window.after_cancel(

                timer_job

            )

        except Exception:

            pass


    db.commit()

    db.close()

    window.destroy()


exit_button = ctk.CTkButton(

    sidebar,

    text="⎋   Exit",

    width=205,

    height=42,

    corner_radius=10,

    fg_color=SIDEBAR,

    hover_color="#2A1D22",

    text_color=MUTED,

    anchor="w",

    font=("Arial", 14, "bold"),

    command=close_app

)


exit_button.pack(

    padx=18,

    pady=4

)


# ============================================================
# WINDOW CLOSE
# ============================================================

window.protocol(

    "WM_DELETE_WINDOW",

    close_app

)


# ============================================================
# START APPLICATION
# ============================================================

show_dashboard()

active_button(

    dashboard_button

)


window.mainloop()