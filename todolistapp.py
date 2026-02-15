import tkinter as tk
from tkinter import messagebox
import csv
import os

CSV_FILE = "tasks.csv"


class TodoList:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self, task, category):
        self.tasks.append({
            "task": task,
            "category": category,
            "completed": False
        })
        self.save_tasks()

    def remove_task(self, index):
        del self.tasks[index]
        self.save_tasks()

    def mark_completed(self, index):
        self.tasks[index]["completed"] = True
        self.save_tasks()

    def save_tasks(self):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Task", "Category", "Completed"])
            for t in self.tasks:
                writer.writerow([t["task"], t["category"], t["completed"]])

    def load_tasks(self):
        if not os.path.exists(CSV_FILE):
            return
        with open(CSV_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.tasks.append({
                    "task": row["Task"],
                    "category": row["Category"],
                    "completed": row["Completed"] == "True"
                })


# ---------------- GUI APPLICATION ----------------

class TodoApp:
    def __init__(self, root):
        self.todo = TodoList()
        self.root = root
        self.root.title("Todo List App")
        self.root.geometry("520x520")
        self.root.configure(bg="#F4F6F8")

        self.create_ui()
        self.refresh_list()

    def create_ui(self):
        tk.Label(
            self.root,
            text="📝 Todo List",
            font=("Segoe UI", 20, "bold"),
            bg="#F4F6F8",
            fg="#333"
        ).pack(pady=10)

        frame = tk.Frame(self.root, bg="#F4F6F8")
        frame.pack(pady=5)

        self.task_entry = tk.Entry(frame, width=30, font=("Segoe UI", 11))
        self.task_entry.grid(row=0, column=0, padx=5, pady=5)

        self.category_var = tk.StringVar(value="Work")
        category_menu = tk.OptionMenu(
            frame,
            self.category_var,
            "Work", "Study", "Personal"
        )
        category_menu.config(font=("Segoe UI", 10), width=10)
        category_menu.grid(row=0, column=1, padx=5)

        add_btn = tk.Button(
            frame,
            text="Add Task",
            bg="#4CAF50",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=12,
            command=self.add_task
        )
        add_btn.grid(row=0, column=2, padx=5)

        self.task_list = tk.Listbox(
            self.root,
            width=65,
            height=15,
            font=("Segoe UI", 10)
        )
        self.task_list.pack(pady=10)

        btn_frame = tk.Frame(self.root, bg="#F4F6F8")
        btn_frame.pack(pady=5)

        tk.Button(
            btn_frame,
            text="Mark Completed",
            bg="#2196F3",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=15,
            command=self.mark_completed
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            btn_frame,
            text="Remove Task",
            bg="#F44336",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=15,
            command=self.remove_task
        ).grid(row=0, column=1, padx=5)

    # ---------------- LOGIC ----------------

    def add_task(self):
        task = self.task_entry.get().strip()
        category = self.category_var.get()

        if not task:
            messagebox.showwarning("Warning", "Task cannot be empty")
            return

        self.todo.add_task(task, category)
        self.task_entry.delete(0, tk.END)
        self.refresh_list()

    def remove_task(self):
        try:
            index = self.task_list.curselection()[0]
            self.todo.remove_task(index)
            self.refresh_list()
        except:
            messagebox.showwarning("Warning", "Select a task first")

    def mark_completed(self):
        try:
            index = self.task_list.curselection()[0]
            self.todo.mark_completed(index)
            self.refresh_list()
        except:
            messagebox.showwarning("Warning", "Select a task first")

    def refresh_list(self):
        self.task_list.delete(0, tk.END)
        for t in self.todo.tasks:
            status = "✅ Completed" if t["completed"] else "⏳ Pending"
            self.task_list.insert(
                tk.END,
                f"{t['task']}  |  {t['category']}  |  {status}"
            )


# ---------------- MAIN ----------------

root = tk.Tk()
app = TodoApp(root)
root.mainloop()
