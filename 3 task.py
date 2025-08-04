import tkinter as tk
from tkinter import messagebox
import re

def check_password_strength():
    password = entry.get()
    
    strength_score = 0

    if len(password) >= 8:
        strength_score += 1
    if re.search(r"[A-Z]", password):
        strength_score += 1
    if re.search(r"[a-z]", password):
        strength_score += 1
    if re.search(r"[0-9]", password):
        strength_score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength_score += 1

    # Strength label and bar
    strength_label.config(text=f"Score: {strength_score}/5")

    if strength_score == 5:
        result.set("Very Strong 💪")
        strength_bar.config(bg="green")
    elif strength_score >= 4:
        result.set("Strong")
        strength_bar.config(bg="lightgreen")
    elif strength_score >= 3:
        result.set("Medium")
        strength_bar.config(bg="orange")
    else:
        result.set("Weak ❌")
        strength_bar.config(bg="red")


# GUI window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(bg="#1e1e2f")

tk.Label(root, text="Enter Password:", font=("Arial", 12), bg="#1e1e2f", fg="white").pack(pady=10)

entry = tk.Entry(root, width=30, show="*", font=("Arial", 12))
entry.pack()

tk.Button(root, text="Check Strength", command=check_password_strength, font=("Arial", 12)).pack(pady=10)

result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 14, "bold"), fg="cyan", bg="#1e1e2f").pack()

strength_label = tk.Label(root, text="Score: 0/5", font=("Arial", 10), fg="yellow", bg="#1e1e2f")
strength_label.pack(pady=5)

strength_bar = tk.Label(root, width=25, height=2, bg="gray")
strength_bar.pack(pady=10)

root.mainloop()
