import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from zxcvbn import zxcvbn
import time

def check_strength():
    password = password_var.get().strip()

    if not password or password == "Enter your password":
        result_box.config(state="normal")
        result_box.delete(1.0, "end")
        result_box.insert("end", "⚠️ Please enter a password.\n")
        result_box.config(state="disabled")
        animate_strength_bar(0)
        percent_label.config(text="0%")
        return

    result = zxcvbn(password)
    score = result['score']
    warning = result['feedback']['warning']
    suggestions = result['feedback']['suggestions']
    crack_time = result['crack_times_display']['offline_fast_hashing_1e10_per_second']
    percent = int((score / 4) * 100)

    if percent < 25:
        level = "Very Weak"
    elif percent < 50:
        level = "Weak"
    elif percent < 75:
        level = "Moderate"
    else:
        level = "Strong"

    result_box.config(state="normal")
    result_box.delete(1.0, "end")
    result_box.insert("end", f"🔐 Password Strength: {percent}%\n")
    result_box.insert("end", f"📊 Level: {level}\n")
    result_box.insert("end", f"🕒 Estimated Crack Time: {crack_time}\n\n")

    if warning:
        result_box.insert("end", f"⚠️ Warning: {warning}\n")
    if suggestions:
        result_box.insert("end", "✅ Suggestions:\n" + "\n".join(f"- {s}" for s in suggestions))

    result_box.config(state="disabled")
    animate_strength_bar(percent)

def animate_strength_bar(percent):
    strength_canvas.delete("bar")
    height = 200
    width = 30
    fill_height = int((percent / 100) * height)

    if percent < 40:
        color = "#e74c3c"
    elif percent < 70:
        color = "#f1c40f"
    else:
        color = "#2ecc71"

    steps = 20
    for i in range(steps + 1):
        intermediate = int((i / steps) * fill_height)
        strength_canvas.delete("bar")
        strength_canvas.create_rectangle(0, height - intermediate, width, height, fill=color, tags="bar")
        percent_label.config(text=f"{int((i / steps) * percent)}%")
        win.update()
        time.sleep(0.01)

def toggle_password():
    if show_var.get():
        input_entry.config(show="")
    else:
        input_entry.config(show="*")

def on_focus_in(event):
    if input_entry.get() == "Enter your password":
        input_entry.delete(0, "end")
        input_entry.config(show="*" if not show_var.get() else "", fg="black")

def on_focus_out(event):
    if input_entry.get() == "":
        input_entry.insert(0, "Enter your password")
        input_entry.config(show="", fg="gray")

win = tk.Tk()
win.title("Krisha: Password Strength Checker")
win.geometry("900x700")
win.config(bg="#0cc6f0")
try:
    win.iconbitmap("lock.ico")
except:
    pass

style = ttk.Style()
style.theme_use("default")
style.configure("TButton",
                font=("Segoe UI", 12, "bold"),
                background="#ffffff",
                foreground="#000000",
                borderwidth=1)
style.map("TButton", background=[('active', '#d1d8e0')])

header_frame = tk.Frame(win, bg="#0cc6f0")
header_frame.pack(pady=20)

try:
    logo_img = Image.open("dora.png").resize((100, 100))
    logo_img = ImageTk.PhotoImage(logo_img)
    tk.Label(header_frame, image=logo_img, bg="#0cc6f0").pack()
except:
    tk.Label(header_frame, text="🛡️", font=("Segoe UI", 48), bg="#0cc6f0").pack()

tk.Label(header_frame, text="KRiShA : P@S$W0Rd $tReNgTh Ch9cKeR", font=("Times New Roman", 26, "bold"), bg="#0cc6f0").pack()
tk.Label(header_frame, text="Team: Doraemon", font=("Segoe UI", 18, "bold"), bg="#0cc6f0").pack()

body_frame = tk.Frame(win, bg="#0cc6f0")
body_frame.pack(pady=10, padx=20, fill="both", expand=True)

left_frame = tk.Frame(body_frame, bg="#0cc6f0")
left_frame.pack(side="left", fill="both", expand=True, padx=10)

input_row = tk.Frame(left_frame, bg="#0cc6f0")
input_row.pack(pady=(0, 10), anchor="w")

tk.Label(input_row, text="Enter Password:", font=("Segoe UI", 14, "bold"), bg="#0cc6f0").pack(side="left", padx=(0, 10))

password_var = tk.StringVar()
input_entry = tk.Entry(input_row, font=("Segoe UI", 14, "bold"), width=30, textvariable=password_var, fg="gray")
input_entry.insert(0, "Enter your password")
input_entry.bind("<FocusIn>", on_focus_in)
input_entry.bind("<FocusOut>", on_focus_out)
input_entry.pack(side="left")

show_var = tk.BooleanVar(value=False)
show_checkbox = tk.Checkbutton(left_frame, text="Show Password", variable=show_var,
                               command=toggle_password, bg="#0cc6f0", font=("Segoe UI", 10, "bold"))
show_checkbox.pack(anchor="w", padx=5)

ttk.Button(left_frame, text="Check Strength", command=check_strength).pack(pady=10)

result_box = tk.Text(left_frame, font=("Segoe UI", 12), height=8, width=55, state="disabled", wrap="word", bd=10)
result_box.pack(pady=10)

right_frame = tk.Frame(body_frame, bg="#0cc6f0")
right_frame.pack(side="right", fill="y", padx=10)

tk.Label(right_frame, text="Strength Meter", font=("Segoe UI", 14, "bold"), bg="#0cc6f0").pack(pady=10)
strength_canvas = tk.Canvas(right_frame, width=30, height=200, bg="#dfe6e9", bd=0, highlightthickness=0)
strength_canvas.pack()
percent_label = tk.Label(right_frame, text="0%", font=("Segoe UI", 12, "bold"), bg="#0cc6f0")
percent_label.pack(pady=5)

footer = tk.Frame(win, bg="#0cc6f0")
footer.pack(pady=10)

tk.Label(footer, text="Created by:", font=("Segoe UI", 12, "bold"), bg="#0cc6f0").pack()
tk.Label(footer, text="Krishna Kumar : GEC JEHANABAD", font=("Segoe UI", 12), bg="#0cc6f0").pack()
tk.Label(footer, text="Priya Ranjan Pandey : BCE BHAGALPUR", font=("Segoe UI", 12), bg="#0cc6f0").pack()
tk.Label(footer, text="Abhishek Kumar : NSIT PATNA", font=("Segoe UI", 12), bg="#0cc6f0").pack()

win.mainloop()