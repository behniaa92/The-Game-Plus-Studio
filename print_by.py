import tkinter as tk


def print_by_run(canvas, app):

    canvas.delete("All", "delete")

    with open('memory.txt', 'r') as f:
        group_name, name, score = f.read().split("\n")

    label_end_score = tk.Label(
        app,
        text=f" The competition has ended.\n"
             f"I hope you had a great competition.\n"
             f"Your score is ( {score} ).\n"
             f"Take a screenshot of the page displayed to you\n"
             f"as quickly as possible, and submit the name of\n"
             f"the person you believe is the killer as soon\n"
             f"as possible.",
        fg="white",
        bg="#282B41",
        font=("Times New Roman", 23)
    )

    canvas.create_window(475, 300, window=label_end_score, anchor="center")