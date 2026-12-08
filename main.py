
import tkinter as tk
import random
import time

# GHOST HACKER PRO
# Safe cyber simulation

BG = "#030806"
GREEN = "#42ff85"

root = tk.Tk()
root.title("GHOST HACKER PRO")
root.configure(bg=BG)
root.geometry("390x700")

title = tk.Label(
    root,
    text="GHOST HACKER PRO",
    fg=GREEN,
    bg=BG,
    font=("Courier", 20, "bold")
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="CYBER SIMULATION V2.0",
    fg=GREEN,
    bg=BG,
    font=("Courier", 11)
)
subtitle.pack()

status = tk.Label(
    root,
    text="SYSTEM ONLINE\nWAITING FOR COMMAND...",
    fg=GREEN,
    bg=BG,
    font=("Courier", 13),
    justify="center"
)
status.pack(pady=50)

def start():
    status.config(
        text="SIMULATION STARTED\n\n"
             "SCANNING DEMO SYSTEM...\n"
             "GENERATING FAKE DATA..."
    )

def reset():
    status.config(
        text="SYSTEM ONLINE\nWAITING FOR COMMAND..."
    )

start_button = tk.Button(
    root,
    text="START SIMULATION",
    command=start,
    bg="#10552d",
    fg="white",
    font=("Courier", 13)
)
start_button.pack(pady=10)

reset_button = tk.Button(
    root,
    text="RESTART",
    command=reset,
    bg="#10552d",
    fg="white",
    font=("Courier", 13)
)
reset_button.pack(pady=10)

footer = tk.Label(
    root,
    text="GHOST_01 | SAFE MODE",
    fg=GREEN,
    bg=BG,
    font=("Courier", 10)
)
footer.pack(side="bottom", pady=20)

root.mainloop()
