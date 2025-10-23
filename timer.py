
import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading

stop_timer = False

def start_timer():
    global stop_timer
    stop_timer = False

    try:
        total_time = int(entry_time.get())
        if total_time <= 0:
            messagebox.showerror("Invalid Input", "Please enter a positive number of seconds greater than 0.")
            return
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid integer number of seconds.")
        return

    start_button.config(state="disabled")
    reset_button.config(state="normal")

    progress_bar["maximum"] = total_time
    progress_bar["value"] = 0
    label_status.config(text="Timer Running...")

    def countdown():
        for remaining in range(total_time, -1, -1):
            if stop_timer:
                return  

            mins, secs = divmod(remaining, 60)
            timer_display.config(text=f"{mins:02d}:{secs:02d}")
            progress_bar["value"] = total_time - remaining
            time.sleep(1)

        if not stop_timer:
            messagebox.showinfo("Time's Up", "Countdown completed ")
            label_status.config(text="Time's Up")
            start_button.config(state="normal")

    threading.Thread(target=countdown, daemon=True).start()

def reset_timer():
    global stop_timer
    stop_timer = True  

    entry_time.delete(0, tk.END)
    progress_bar["value"] = 0
    timer_display.config(text="00:00")
    label_status.config(text="Enter time and start timer")
    start_button.config(state="normal")
    reset_button.config(state="disabled")

root = tk.Tk()
root.title("Countdown Timer")
root.geometry("420x550")
root.resizable(0, 0)
root.configure(bg="#F7FAFC")

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 12, "bold"), padding=6)
style.configure("TProgressbar", thickness=25)

tk.Label(root, text="Countdown Timer", font=("Segoe UI", 22, "bold"), bg="#F7FAFC", fg="#2C3E50").pack(pady=25)

frame = tk.Frame(root, bg="white", bd=2 )
frame.pack( pady=10)

tk.Label(frame, text="Enter Time (seconds):", font=("Segoe UI", 13, "bold"), bg="white").pack(pady=(25, 5))
entry_time = ttk.Entry(frame, font=("Segoe UI", 13), justify="center", width=20)
entry_time.pack(pady=(0, 20))

timer_display = tk.Label(frame, text="00:00", font=("Segoe UI", 38, "bold"), fg="#2C3E50", bg="white")
timer_display.pack(pady=10)

progress_bar = ttk.Progressbar(frame, orient="horizontal", mode="determinate", length=300)
progress_bar.pack(pady=(20, 25))

label_status = tk.Label(frame, text="Enter time and start timer", font=("Segoe UI", 12), bg="white", fg="#34495E")
label_status.pack(pady=5)

button_frame = tk.Frame(root, bg="#F7FAFC")
button_frame.pack(pady=25)

start_button = ttk.Button(button_frame, text="Start Timer", command=start_timer)
start_button.grid(row=0, column=0, padx=15)

reset_button = ttk.Button(button_frame, text="Reset", command=reset_timer, state="disabled")
reset_button.grid(row=0, column=1, padx=15)

root.mainloop()
