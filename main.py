import tkinter as tk
from datetime import datetime, timezone, timedelta

# Optional: set your local timezone (Sydney AEDT is UTC+11 during daylight saving)
LOCAL_OFFSET = timedelta(hours=11)  # Adjust if your local offset changes
LOCAL_TZ = timezone(LOCAL_OFFSET)

# Target: midnight on Jan 1, 2026 in your local time
TARGET = datetime(2026, 1, 1, 0, 0, 0, tzinfo=LOCAL_TZ)

def format_delta(delta_seconds: int) -> str:
    days = delta_seconds // 86400
    rem = delta_seconds % 86400
    hours = rem // 3600
    rem %= 3600
    minutes = rem // 60
    seconds = rem % 60
    return f"{days}d {hours}h {minutes}m {seconds}s"

def update():
    now = datetime.now(LOCAL_TZ)
    diff = TARGET - now
    if diff.total_seconds() <= 0:
        label.config(text="Happy New Year 2026! 🎉")
    else:
        label.config(text=format_delta(int(diff.total_seconds())))
        root.after(1000, update)

root = tk.Tk()
root.title("Countdown to Jan 1, 2026")

label = tk.Label(root, font=("Segoe UI", 32), padx=20, pady=20)
label.pack()

update()
root.mainloop()
