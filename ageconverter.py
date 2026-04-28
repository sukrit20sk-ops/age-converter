import tkinter as tk
from datetime import date

def calculate_age():
    user_name = name_entry.get()
    try:
        birth_day = int(day_entry.get())
        birth_month = int(month_entry.get())
        birth_year = int(year_entry.get())
        today = date.today()
        age = today.year - birth_year - ((today.month, today.day) < (birth_month, birth_day))
        result_text = f"Hello {user_name}!\nYou are {age} years old."
        result_label.config(text=result_text, fg="#2E7D32")
    except ValueError:
        result_label.config(text="Please enter valid numeric date values!", fg="#C62828")

root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.configure(bg="#F5F5F5")

header = tk.Label(root, text="Age Calculator", font=("Arial", 18, "bold"), bg="#F5F5F5", pady=20)
header.pack()

form_frame = tk.Frame(root, bg="#F5F5F5")
form_frame.pack(pady=10)

lbl_style = {"bg": "#F5F5F5", "font": ("Arial", 10)}
ent_style = {"font": ("Arial", 10), "width": 20}

tk.Label(form_frame, text="Name:", **lbl_style).grid(row=0, column=0, sticky="e", pady=5, padx=5)
name_entry = tk.Entry(form_frame, **ent_style)
name_entry.grid(row=0, column=1, pady=5)

tk.Label(form_frame, text="Birth Day (DD):", **lbl_style).grid(row=1, column=0, sticky="e", pady=5, padx=5)
day_entry = tk.Entry(form_frame, **ent_style)
day_entry.grid(row=1, column=1, pady=5)
tk.Label(form_frame, text="Birth Month (MM):", **lbl_style).grid(row=2, column=0, sticky="e", pady=5, padx=5)
month_entry = tk.Entry(form_frame, **ent_style)
month_entry.grid(row=2, column=1, pady=5)
tk.Label(form_frame, text="Birth Year (YYYY):", **lbl_style).grid(row=3, column=0, sticky="e", pady=5, padx=5)
year_entry = tk.Entry(form_frame, **ent_style)
year_entry.grid(row=3, column=1, pady=5)
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age, 
                        bg="#1976D2", fg="white", font=("Arial", 10, "bold"), 
                        padx=20, pady=5)
calc_button.pack(pady=20)
result_label = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="#F5F5F5", wraplength=350)
result_label.pack(pady=10)

root.mainloop()