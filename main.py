from tkinter import *
import math

# Constants for colors and timer settings
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# Global variables
reps = 0
timer = None


# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    """Resets the timer and all related UI elements."""
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    title_label.config(text="Timer")
    check_mark.config(text="")
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    """Starts the timer based on the current repetition count."""
    global reps
    reps += 1
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        # Long break every 8th work session
        title_label.config(text="Long Break", font=(FONT_NAME, 40, "bold"), fg="red", bg=GREEN)
        return count_down(long_break_sec)

    elif reps % 2 == 1:
        # Work time on odd sessions
        title_label.config(text="Work Time", font=(FONT_NAME, 40, "bold"), fg=YELLOW, bg=GREEN)
        return count_down(work_sec)

    elif reps % 2 == 0:
        # Short break on even sessions (excluding 8th)
        title_label.config(text="Short Break", font=(FONT_NAME, 40, "bold"), fg=PINK, bg=GREEN)
        return count_down(short_break_sec)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    """Handles the countdown timer."""
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        # When timer reaches 0, start the next timer session
        start_timer()
        mark = ""
        work_sessions = math.floor(reps / 2)
        for _ in range(work_sessions):
            mark += "✔"
        check_mark.config(text=mark)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=GREEN)

# Tomato image
tomato_img = PhotoImage(file="tomato.png")

# Title label
title_label = Label(text="Timer", font=(FONT_NAME, 40, "bold"), fg=PINK, bg=GREEN)
title_label.grid(column=1, row=0)

# Canvas for displaying the tomato image and timer
canvas = Canvas(width=200, height=224, bg=GREEN, highlightthickness=0)
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 30, "bold"))
canvas.grid(column=1, row=1)

# Start button
start_button = Button(text="Start", font=(FONT_NAME, 8, "bold"), highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)

# Reset button
reset_button = Button(text="Reset", font=(FONT_NAME, 8, "bold"), highlightthickness=0, command=reset_timer)
reset_button.grid(column=2, row=2)

# Check mark display
check_mark = Label(fg=PINK, bg=GREEN)
check_mark.grid(column=1, row=3)

window.mainloop()
