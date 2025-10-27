# Add tasks
from datetime import datetime

tasks = []

print("===Add new task===")
task_name = input("Enter task name: ")
due_date_str = input("Enter due date(YYYY-MM-DD): ")

try:
    due_date = datetime.strptime(due_date_str, "%Y-%M-%D")
    task = {"task": task_name, "due": due_date}
    tasks.append(task)
    print(f"task '{task_name} added successfully! Due on {due_date.strftime('%Y-%M-%D')}")

except ValueError:
    print("Invalid date form. Please use YYYY-MM-DD.")

# View all tasks
if not tasks:
    print("No tasks added yet.")
else:
    print("\n=== Your tasks ===")

    #Sort by due date
    tasks = sorted(tasks, key=lambda x: x["due"])
    for i, t in enumerate(tasks, start=1):
        due = t["due"].strftime("%Y-%M-%D")
        print(f"{i}. {t['task']} - Due: {due}") 

# Checking task status
print("=== Task Status ===")
for t in tasks:
    delta = (t["due"] - today).days
    due_date = t["due"].strftime("%Y-%m-%d")

    if delta < 0:
        print(f"❌ {t['task']} — OVERDUE! (Due {due_date})")
    elif delta <= 3:
        print(f"⚠️ {t['task']} — Due soon ({delta} days left, Due {due_date})")
    else:
        print(f"✅ {t['task']} — On time ({delta} days left, Due {due_date})")

# Sort tasks by due date (earliest first)
tasks.sort(key=lambda x: x["due"])

print("\n=== Tasks Sorted by Due Date ===")
for i, t in enumerate(tasks, start=1):
    due_date = t["due"].strftime("%Y-%m-%d")
    print(f"{i}. {t['task']} — Due: {due_date}")