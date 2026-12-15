import tkinter as tk
from PIL import ImageTk, Image
from datetime import datetime
import fitz
from clues import clues_run


def end_time(app, canvas, label_score):

    now = datetime.now().strftime("%H:%M:%S")
    time_now = datetime.strptime(now, "%H:%M:%S")
    time = datetime.strptime("9:02:05", "%H:%M:%S")
    t = time - time_now

    if time_now > time:

        canvas.delete("delete")
        clues_run(app, canvas, label_score)

    elif time_now <= time:

        label_time = tk.Label(
            app,
            text=f"{t}",
            font=("Times New Roman", 15, "bold"),
            fg="black",
            bg="white",
            bd=2,
            relief="ridge"
        )

        canvas.create_window(
            190, 45,
            window=label_time,
            anchor="center",
            width=85,
            height=35,
            tags="time"
        )

        canvas.after(
            1000,
            lambda: (
                canvas.delete('time'),
                end_time(app, canvas, label_score)
            )
        )


def evidence_run(group_name, name, score, app, canvas):

    label_group_name = tk.Label(
        app,
        text=f"{group_name}",
        font=("Times New Roman", 10, "bold"),
        fg="black",
        bg="white",
        bd=2,
        relief="ridge"
    )

    label_name = tk.Label(
        app,
        text=f"{name}",
        font=("Times New Roman", 10, "bold"),
        fg="black",
        bg="white",
        bd=2,
        relief="ridge"
    )

    label_score = tk.Label(
        app,
        text=f"{score}",
        font=("Times New Roman", 15, "bold"),
        fg="black",
        bg="white",
        bd=2,
        relief="ridge"
    )

    canvas.create_window(
        839, 45,
        window=label_name,
        anchor="center",
        width=165,
        height=35
    )

    canvas.create_window(
        85, 45,
        window=label_group_name,
        anchor="center",
        width=115,
        height=35
    )

    canvas.create_window(
        712, 45,
        window=label_score,
        anchor="center",
        width=80,
        height=35
    )

    canvas.create_rectangle(
        0, 68, 953, 71,
        fill="white",
        outline="#f1f1f1"
    )

    canvas.after(
        0,
        lambda: end_time(app, canvas, label_score)
    )

    with fitz.open('lll.pdf') as pdf:

        for n in range(len(pdf)):

            page = pdf.load_page(n)
            pix = page.get_pixmap()

            pix.save(f"Image/page_{n+1}.png")
            m = len(pdf)

    def first_image():

        def print_rules():

            Image_for_text = ImageTk.PhotoImage(
                Image.open("Image/background_for_text.png")
            )

            canvas.image_page = Image_for_text

            label_print_rules = tk.Label(
                app,
                text="Welcome to the Rules Section!\n"
                     "In this section, you must enter the Observations "
                     "section yourself, read the details, and remember "
                     "that time is limited.",
                image=Image_for_text,
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="#eaf2ff",
                bd=2,
                relief="ridge",
                compound='center'
            )

            canvas.create_window(
                475, 295,
                window=label_print_rules,
                anchor="center",
                width=850,
                height=400,
                tags="delete"
            )

            button_exit = tk.Label(
                app,
                text='Back',
                font=("Times New Roman", 15, "bold"),
                bd=2,
                relief="raised",
                fg="black",
                bg="white"
            )

            button_exit.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    first_image()
                )
            )

            canvas.create_window(
                475, 544,
                window=button_exit,
                anchor="center",
                width=885,
                height=50,
                tags="delete"
            )

        button_evidence = tk.Label(
            app,
            text="Evidence",
            font=("Times New Roman", 13, "bold"),
            fg="black",
            bg="white",
            bd=2,
            relief="raised"
        )

        button_evidence.bind(
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                scroll(1)
            )
        )

        button_rules = tk.Label(
            app,
            text="Rules",
            font=("Times New Roman", 13, "bold"),
            fg="black",
            bg="white",
            bd=2,
            relief="raised"
        )

        button_rules.bind(
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                print_rules()
            )
        )

        title = ImageTk.PhotoImage(
            Image.open("Image/game_name.png").resize((578, 388))
        )

        canvas.image_page = title

        canvas.create_image(
            475, 295,
            image=title,
            tags="delete"
        )

        canvas.create_window(
            700, 547,
            window=button_evidence,
            anchor="center",
            width=442,
            height=50,
            tags="delete"
        )

        canvas.create_window(
            250, 547,
            window=button_rules,
            anchor="center",
            width=442,
            height=50,
            tags="delete"
        )

    def scroll(n):

        image = ImageTk.PhotoImage(
            Image.open(f"Image/page_{n}.png").resize((790, 485))
        )

        canvas.image_page = image

        border = tk.Label(
            app,
            image=image,
            bd=8,
            relief="ridge"
        )

        canvas.create_window(
            428, 324,
            window=border,
            anchor="center",
            width=800,
            height=495,
            tags="delete"
        )

        if n == 1:

            button_next = tk.Label(
                app,
                text="Next",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_next.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    scroll(n+1)
                )
            )

            label_n = tk.Label(
                app,
                text=f"{n} / {m}",
                font=("Times New Roman", 11, "bold"),
                fg="black",
                bg="white",
                bd=3,
                relief="ridge"
            )

            button_exit = tk.Label(
                app,
                text="Exit",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_exit.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    first_image()
                )
            )

            canvas.create_window(
                877, 496,
                window=button_exit,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                877, 248,
                window=label_n,
                anchor="center",
                width=70,
                height=35,
                tags="delete"
            )

            canvas.create_window(
                877, 124,
                window=button_next,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

        elif n == m:

            button_back = tk.Label(
                app,
                text="Previous",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_back.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    scroll(n-1)
                )
            )

            label_n = tk.Label(
                app,
                text=f"{n} / {m}",
                font=("Times New Roman", 11, "bold"),
                fg="black",
                bg="white",
                bd=3,
                relief="ridge"
            )

            button_exit = tk.Label(
                app,
                text="Exit",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_exit.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    first_image()
                )
            )

            canvas.create_window(
                877, 496,
                window=button_exit,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                877, 248,
                window=label_n,
                anchor="center",
                width=70,
                height=35,
                tags="delete"
            )

            canvas.create_window(
                877, 372,
                window=button_back,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

        else:

            button_back = tk.Label(
                app,
                text="Previous",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_back.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    scroll(n - 1)
                )
            )

            label_n = tk.Label(
                app,
                text=f"{n} / {m}",
                font=("Times New Roman", 11, "bold"),
                fg="black",
                bg="white",
                bd=3,
                relief="ridge"
            )

            button_next = tk.Label(
                app,
                text="Next",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_next.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    scroll(n + 1)
                )
            )

            button_exit = tk.Label(
                app,
                text="Exit",
                font=("Times New Roman", 16, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_exit.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    first_image()
                )
            )

            canvas.create_window(
                877, 496,
                window=button_exit,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                877, 248,
                window=label_n,
                anchor="center",
                width=70,
                height=35,
                tags="delete"
            )

            canvas.create_window(
                877, 372,
                window=button_back,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                877, 124,
                window=button_next,
                anchor="center",
                width=90,
                height=50,
                tags="delete"
            )

    first_image()