# 🗓️ Task Reminder App (Python)

A simple **command-line Task Reminder application** built in Python.
This program allows you to **add, view, and track tasks with due dates**, automatically highlighting **overdue** and **upcoming** tasks.

It’s a great beginner project to practice:

* Python fundamentals
* Datetime handling
* Lists & dictionaries
* Sorting, filtering, and comprehensions
* File handling (optional)

---

## 🚀 Features

✅ **Add new tasks** with names and due dates
✅ **View all tasks** in a clean, sorted list
✅ **Detect overdue and upcoming tasks**
✅ **Sort tasks by due date** automatically
✅ *(Optional)* Save and load tasks from a file

---

## 🧠 Concepts Practiced

* **Datetime module** → comparing and formatting dates
* **Loops & conditionals** → control program flow
* **F-strings** → cleaner, readable output
* **Lambdas and sorting** → ordering tasks chronologically
* **List comprehensions** → filtering overdue/upcoming tasks
* **File I/O (optional)** → persistence with JSON

---

## 📂 Project Structure

```
task_reminder/
│
├── task_reminder.py      # Main program file
├── tasks.json            # Optional file for saved tasks
└── README.md             # Project documentation
```

---

## ⚙️ Installation & Setup

1. **Clone or download** this repository:

   ```bash
   git clone https://github.com/yourusername/task-reminder.git
   cd task-reminder
   ```

2. **Run the program:**

   ```bash
   python task_reminder.py
   ```

3. **Follow on-screen prompts** to add, view, and track tasks.

---

## 🧩 Example Usage

```
=== Task Reminder ===
1. Add Task
2. View All Tasks
3. View Upcoming Tasks
4. View Overdue Tasks
5. Exit

> 1
Enter task name: Submit report
Enter due date (YYYY-MM-DD): 2025-10-20
Task 'Submit report' added successfully! Due on 2025-10-20.

> 3
Upcoming tasks (within 3 days):
- Submit report — due 2025-10-20
```

---

## 💾 (Optional) File Saving

Add JSON-based saving so tasks persist after program exit:

```python
import json

with open("tasks.json", "w") as f:
    json.dump(tasks, f, default=str)
```

To load on startup:

```python
with open("tasks.json", "r") as f:
    tasks = json.load(f)
```

---

## 🧰 Requirements

* Python 3.8+
* No external libraries needed *(built entirely with the standard library)*

---

## 💡 Future Improvements

* Add **color-coded output** (using `colorama`)
* Add **command-line arguments** (`argparse`)
* Integrate **email or system notifications**
* Build a **GUI version** with Tkinter or PyQt

---

## 🧑‍💻 Author

**Your Name**
📧 [[your.email@example.com](mailto:your.email@example.com)]
💼 [LinkedIn or GitHub Profile Link]

---

## 🏁 License

This project is open-source under the **MIT License** — free to use and modify.
