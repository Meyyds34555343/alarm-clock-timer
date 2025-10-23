
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import time
import threading
import winsound

def set_alarm():
   
    if entry_hour.get() == "":
        messagebox.showerror("Input Error", "Please enter a value for Hours")
        return
    if entry_minute.get() == "":
        messagebox.showerror("Input Error", "Please enter a value for Minutes")
        return
    if entry_second.get() == "":
        messagebox.showerror("Input Error", "Please enter a value for Seconds")
        return

    try:
        hours = int(entry_hour.get())
    except ValueError:
        messagebox.showerror("Input Error", "Hours must be a number")
        return
    if hours < 0:
        messagebox.showerror("Input Error", "Hours cannot be negative")
        return

    try:
        minutes = int(entry_minute.get())
    except ValueError:
        messagebox.showerror("Input Error", "Minutes must be a number")
        return
    if minutes < 0:
        messagebox.showerror("Input Error", "Minutes cannot be negative")
        return

    try:
        seconds = int(entry_second.get())
    except ValueError:
        messagebox.showerror("Input Error", "Seconds must be a number")
        return
    if seconds < 0:
        messagebox.showerror("Input Error", "Seconds cannot be negative")
        return

    total_seconds = hours * 3600 + minutes * 60 + seconds
    if total_seconds == 0:
        messagebox.showerror("Input Error", "Please enter a time greater than 0")
        return

    messagebox.showinfo("Alarm Set", f"Alarm will ring in {hours}h {minutes}m {seconds}s")
    threading.Thread(target=alarm_countdown, args=(total_seconds,), daemon=True).start()

def alarm_countdown(total_seconds):
    while total_seconds > 0:
        hrs, rem = divmod(total_seconds, 3600)
        mins, secs = divmod(rem, 60)
        time_str = f"{hrs:02d}:{mins:02d}:{secs:02d}"
        countdown_label.config(text=time_str)
        time.sleep(1)
        total_seconds -= 1

    countdown_label.config(text="00:00:00")

    for _ in range(5):
        winsound.Beep(1000, 500)
    messagebox.showinfo("alarm", "Time's up")

root = tk.Tk()
root.title("Countdown Alarm Clock")
root.geometry("400x420")
root.resizable(0,0)
root.configure(bg="#f0f0f0")

tk.Label(root, text="Countdown Alarm", font=("Arial", 22, "bold"), bg="#f0f0f0").pack(pady=15)

frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

tk.Label(frame, text="Hours", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=5)
entry_hour = ttk.Entry(frame, width=5, font=("Arial", 12))
entry_hour.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Minutes", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5)
entry_minute = ttk.Entry(frame, width=5, font=("Arial", 12))
entry_minute.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Seconds", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=5)
entry_second = ttk.Entry(frame, width=5, font=("Arial", 12))
entry_second.grid(row=2, column=1, padx=10, pady=5)

tk.Button(root, text="Set Alarm", command=set_alarm, bg="#4CAF50", fg="white",
          font=("Arial", 14, "bold"), width=20).pack(pady=15)

countdown_label = tk.Label(root, text="00:00:00", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333")
countdown_label.pack(pady=10)

root.mainloop()
