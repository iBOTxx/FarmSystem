import tkinter as tk
from tkinter import messagebox

# ---------------- User Authentication ----------------
users = {"admin": "1234"}  # Pre-added account

# ---------------- Livestock Data Storage ----------------
livestock_data = {
    "Cattle": [],
    "Pig": [],
    "Horse": [],
    "Chicken": [],
    "Sheep": []
}

# ---------------- Main App ----------------
root = tk.Tk()
root.title("Farm Management System")
root.geometry("1920x1080")  # Set window size to Full HD

page_stack = []  # Navigation history

# ---------------- Navigation Functions ----------------
def show_frame(frame):
    if page_stack:
        page_stack[-1].pack_forget()
    frame.pack(fill="both", expand=True)
    page_stack.append(frame)

def go_back():
    if len(page_stack) > 1:
        page_stack[-1].pack_forget()
        page_stack.pop()
        page_stack[-1].pack(fill="both", expand=True)

# ---------------- Authentication Functions ----------------
def login():
    username = login_username.get()
    password = login_password.get()
    if username in users and users[username] == password:
        welcome_label.config(text=f"Welcome, {username}")
        show_frame(data_frame)
    else:
        messagebox.showerror("Error", "Invalid username or password.")

def register():
    username = reg_username.get()
    password = reg_password.get()
    confirm = reg_confirm.get()
    if username in users:
        messagebox.showerror("Error", "Username already exists!")
    elif password != confirm:
        messagebox.showerror("Error", "Passwords do not match!")
    elif username == "" or password == "":
        messagebox.showerror("Error", "All fields required!")
    else:
        users[username] = password
        messagebox.showinfo("Success", "Registration complete! You can log in now.")
        go_back()

# ---------------- Livestock Management Page ----------------
def open_livestock_page(animal_type):
    page = tk.Frame(root)
    tk.Button(page, text="← Back", command=go_back).pack(anchor="w")
    tk.Label(page, text=f"{animal_type} Management", font=("Arial", 18, "bold")).pack(pady=10)

    # ---------------- ID Search ----------------
    search_frame = tk.Frame(page)
    search_frame.pack(pady=5)
    tk.Label(search_frame, text="Search by ID:").pack(side="left")
    search_entry = tk.Entry(search_frame, width=30)
    search_entry.pack(side="left", padx=5)
    
    listbox = tk.Listbox(page, width=150, height=20)
    listbox.pack(pady=10, padx=20)

    # Refresh listbox display
    def refresh_list(filtered=None):
        listbox.delete(0, tk.END)
        animals_to_show = filtered if filtered is not None else livestock_data[animal_type]
        for idx, animal in enumerate(animals_to_show):
            listbox.insert(
                tk.END,
                f"{idx+1}. ID: {animal['ID']}, Age: {animal['Age']}, Weight: {animal['Weight']}kg, "
                f"Health: {animal['Health']}, Parents: {animal['Parents']}, Pin: {animal['Pin']}, "
                f"DOB: {animal['DOB']}, DOD: {animal['DOD']}"
            )
    refresh_list()

    # Search function
    def search_id():
        search_text = search_entry.get().strip()
        if search_text == "":
            refresh_list()
        else:
            filtered = [animal for animal in livestock_data[animal_type] if search_text.lower() in animal["ID"].lower()]
            refresh_list(filtered)

    tk.Button(search_frame, text="Search", command=search_id, width=15).pack(side="left", padx=5)

    # Entry fields for adding new animals
    fields = ["ID", "Age", "Weight", "Health", "Parents", "Pin", "DOB", "DOD"]
    entries = {}
    for field in fields:
        tk.Label(page, text=field).pack()
        entry = tk.Entry(page, width=50)
        entry.pack()
        entries[field] = entry

    def clear_entries():
        for entry in entries.values():
            entry.delete(0, tk.END)

    def add_animal():
        animal = {key: entries[key].get() for key in fields}
        if animal["ID"] == "" or animal["Age"] == "" or animal["Weight"] == "":
            messagebox.showerror("Error", "ID, Age, and Weight are required.")
            return
        livestock_data[animal_type].append(animal)
        refresh_list()
        clear_entries()

    def remove_animal():
        try:
            selected = listbox.curselection()[0]
            livestock_data[animal_type].pop(selected)
            refresh_list()
        except IndexError:
            messagebox.showerror("Error", "Please select an animal to remove.")

    # ---------------- Edit Pop-Up ----------------
    def edit_animal_popup():
        popup = tk.Toplevel(root)
        popup.title(f"Edit {animal_type}")
        popup.geometry("1000x800")  # Larger popup for 1920x1080

        tk.Label(popup, text=f"Select {animal_type} to Edit", font=("Arial", 16, "bold")).pack(pady=5)

        edit_listbox = tk.Listbox(popup, width=120, height=15)
        edit_listbox.pack(pady=10)

        for idx, animal in enumerate(livestock_data[animal_type]):
            edit_listbox.insert(tk.END,
                f"{idx+1}. ID: {animal['ID']}, Age: {animal['Age']}, Weight: {animal['Weight']}kg")

        popup_entries = {}
        for field in fields:
            tk.Label(popup, text=field).pack()
            entry = tk.Entry(popup, width=50)
            entry.pack()
            popup_entries[field] = entry

        selected_index = [-1]

        def load_selected(event):
            try:
                selected = edit_listbox.curselection()[0]
                selected_index[0] = selected
                animal = livestock_data[animal_type][selected]
                for field in fields:
                    popup_entries[field].delete(0, tk.END)
                    popup_entries[field].insert(0, animal[field])
            except IndexError:
                pass

        edit_listbox.bind("<<ListboxSelect>>", load_selected)

        def confirm_edit():
            if selected_index[0] == -1:
                messagebox.showerror("Error", "Please select an animal to edit.")
                return
            livestock_data[animal_type][selected_index[0]] = {field: popup_entries[field].get() for field in fields}
            refresh_list()
            popup.destroy()

        tk.Button(popup, text="Confirm Edit", command=confirm_edit, width=20, height=2).pack(pady=10)

    # Buttons
    tk.Button(page, text="Add Animal", command=add_animal, width=20, height=2).pack(pady=5)
    tk.Button(page, text="Edit", command=edit_animal_popup, width=20, height=2).pack(pady=5)
    tk.Button(page, text="Remove Selected", command=remove_animal, width=20, height=2).pack(pady=5)

    show_frame(page)

# ---------------- Passed Livestock Page ----------------
def show_passed_livestock():
    page = tk.Frame(root)
    tk.Button(page, text="← Back", command=go_back).pack(anchor="w")
    tk.Label(page, text="Passed Livestock", font=("Arial", 16, "bold")).pack(pady=10)

    listbox = tk.Listbox(page, width=150, height=25)
    listbox.pack(pady=10, padx=20)

    # Populate with all livestock that have DOD
    for animal_type, animals in livestock_data.items():
        for idx, animal in enumerate(animals):
            if animal["DOD"]:  # Only show if DOD is filled
                listbox.insert(tk.END,
                    f"{animal_type} - ID: {animal['ID']}, Age: {animal['Age']}, Weight: {animal['Weight']}kg, "
                    f"Health: {animal['Health']}, Parents: {animal['Parents']}, Pin: {animal['Pin']}, "
                    f"DOB: {animal['DOB']}, DOD: {animal['DOD']}"
                )

    show_frame(page)

# ---------------- Frames ----------------
# Login Frame
login_frame = tk.Frame(root)
tk.Label(login_frame, text="Login", font=("Arial", 24, "bold")).pack(pady=10)
tk.Label(login_frame, text="Username").pack()
login_username = tk.Entry(login_frame, width=50)
login_username.pack()
tk.Label(login_frame, text="Password").pack()
login_password = tk.Entry(login_frame, show="*", width=50)
login_password.pack()
tk.Button(login_frame, text="Login", command=login, width=20, height=2).pack(pady=10)
tk.Button(login_frame, text="Register", command=lambda: show_frame(register_frame), width=20, height=2).pack()

# Registration Frame
register_frame = tk.Frame(root)
tk.Button(register_frame, text="← Back", command=go_back, width=10).pack(anchor="w")
tk.Label(register_frame, text="Register", font=("Arial", 24, "bold")).pack(pady=10)
tk.Label(register_frame, text="Username").pack()
reg_username = tk.Entry(register_frame, width=50)
reg_username.pack()
tk.Label(register_frame, text="Password").pack()
reg_password = tk.Entry(register_frame, show="*", width=50)
reg_password.pack()
tk.Label(register_frame, text="Confirm Password").pack()
reg_confirm = tk.Entry(register_frame, show="*", width=50)
reg_confirm.pack()
tk.Button(register_frame, text="Submit", command=register, width=20, height=2).pack(pady=10)

# Data Page Frame
data_frame = tk.Frame(root)
tk.Button(data_frame, text="← Back", command=go_back, width=10).pack(anchor="w")
welcome_label = tk.Label(data_frame, text="", font=("Arial", 16, "italic"))
welcome_label.pack(pady=5)
tk.Button(data_frame, text="Livestock Data", font=("Arial", 16, "bold"), width=25, height=3,
          command=lambda: show_frame(livestock_frame)).pack(pady=20)
tk.Button(data_frame, text="Grain Data", font=("Arial", 16, "bold"), width=25, height=3,
          command=lambda: show_frame(grain_frame)).pack(pady=20)

# Livestock Frame
livestock_frame = tk.Frame(root)
tk.Button(livestock_frame, text="← Back", command=go_back, width=10).pack(anchor="w")
tk.Label(livestock_frame, text="Livestock Data", font=("Arial", 20, "bold")).pack(pady=10)
for animal in livestock_data.keys():
    tk.Button(livestock_frame, text=f"{animal} Data", font=("Arial", 14), width=25, height=3,
              command=lambda a=animal: open_livestock_page(a)).pack(pady=10)

# Passed Livestock button
tk.Button(livestock_frame, text="Passed Livestock", font=("Arial", 14), width=25, height=3,
          command=show_passed_livestock).pack(pady=10)

# Grain Frame
grain_frame = tk.Frame(root)
tk.Button(grain_frame, text="← Back", command=go_back, width=10).pack(anchor="w")
tk.Label(grain_frame, text="🌾 Grain Data", font=("Arial", 20, "bold")).pack(pady=10)
grain_info = tk.Label(grain_frame,
                      text="This section could display information about wheat, corn, barley, etc.",
                      font=("Arial", 14), wraplength=800, justify="center")
grain_info.pack(pady=20)

# ---------------- Start App ----------------
show_frame(login_frame)
root.mainloop()