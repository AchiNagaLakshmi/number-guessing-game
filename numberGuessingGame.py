import random
import tkinter as tk
from tkinter import messagebox

number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        attempts += 1

        if guess < number:
            result_label.config(text="Too low! Try again.")
        elif guess > number:
            result_label.config(text="Too high! Try again.")
        else:
            messagebox.showinfo(
                "Congratulations",
                f"You guessed the number in {attempts} attempts!"
            )
            root.destroy()
    except ValueError:
        result_label.config(text="Please enter a valid number.")

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x300")

tk.Label(root, text="Guess a number (1–100):").pack(pady=50)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Check", command=check_guess).pack(pady=50)

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()