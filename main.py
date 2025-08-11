import tkinter as tk
from tkinter import messagebox

# Store students in a list
students = []

# Add student to list
def add_student():
    roll = entry_roll.get()
    name = entry_name.get()
    student_class = entry_class.get()
    section = entry_section.get()

    if not roll or not name or not student_class or not section:
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    student = {
        "Roll": roll,
        "Name": name,
        "Class": student_class,
        "Section": section
    }
    students.append(student)
    messagebox.showinfo("Success", f"Student '{name}' added!")
    clear_fields()
    display_students()

# Show all students in text box
def display_students():
    text_display.delete('1.0', tk.END)
    if not students:
        text_display.insert(tk.END, "No student records.\n")
        return
    for s in students:
        info = f"Roll: {s['Roll']} | Name: {s['Name']} | Class: {s['Class']} | Section: {s['Section']}\n"
        text_display.insert(tk.END, info)

# Clear input fields
def clear_fields():
    entry_roll.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_class.delete(0, tk.END)
    entry_section.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Student Management System")
root.geometry("500x450")
root.resizable(False, False)

# Labels and Entries
tk.Label(root, text="Roll Number").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_roll = tk.Entry(root, width=30)
entry_roll.grid(row=0, column=1)

tk.Label(root, text="Name").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=1, column=1)

tk.Label(root, text="Class").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_class = tk.Entry(root, width=30)
entry_class.grid(row=2, column=1)

tk.Label(root, text="Section").grid(row=3, column=0, padx=10, pady=5, sticky="w")
entry_section = tk.Entry(root, width=30)
entry_section.grid(row=3, column=1)

# Buttons
tk.Button(root, text="Add Student", width=20, command=add_student).grid(row=4, column=0, pady=10)
tk.Button(root, text="Clear Fields", width=20, command=clear_fields).grid(row=4, column=1)

# Display Area
text_display = tk.Text(root, height=15, width=58)
text_display.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

# Run the GUI
root.mainloop()