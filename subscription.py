import tkinter as tk
from PIL import ImageTk, Image
import os
from datetime import datetime
from evidence import evidence_run


def subscription_run():

    app = tk.Tk()
    app.title("The Game Plus Studio")
    app.geometry("950x600")
    app.configure(background="#0a0c25")

    canvas = tk.Canvas(
        app,
        width=903,
        height=553,
        bg="#282B41",
        highlightbackground="#0a0c25",
        bd=20,
        relief="groove"
    )

    canvas.pack(expand=True)

    app.minsize(950, 600)
    app.maxsize(950, 600)

    Entry_group_name = None
    Entry_name = None
    value = None
    score = 0

    list_name = {
        'None': ['None_1', 'None_2', 'None_3']
    }

    def error204_show():

        canvas.delete("all")

        error_204 = ImageTk.PhotoImage(
            Image.open("Image/error204.png").resize((400, 400))
        )

        canvas.image = error_204

        canvas.create_image(
            475, 240,
            image=error_204
        )

        label_error = tk.Label(
            app,
            text='The competition has not started yet.',
            font=('Times New Roman', 23, "bold"),
            fg="white",
            bg="#2a2c45"
        )

        canvas.create_window(
            475, 500,
            window=label_error,
            anchor="center"
        )

        app.after(500, check_time)

    def check_time():

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        time_now = datetime.strptime(now, "%Y-%m-%d %H:%M:%S")

        if (
            datetime.strptime(
                "2026-11-5 15:37:00",
                "%Y-%m-%d %H:%M:%S"
            ) <= time_now
        ):

            with open("memory.txt", "r", encoding="utf-8") as f:

                Entry_group_name, Entry_name, score = (
                    f.read()
                ).split("\n")

            canvas.delete("all")

            evidence_run(
                Entry_group_name,
                Entry_name,
                int(score),
                app,
                canvas
            )

            """elif (time_now < datetime.strptime("2026-06-06 11:00:00", "%Y-%m-%d %H:%M:%S"))"""

        else:

            error204_show()

    def create_name_1():

        global Entry_name, value

        Entry_name = value[0]
        open_app()

    def create_name_2():

        global Entry_name, value

        Entry_name = value[1]
        open_app()

    def create_name_3():

        global Entry_name, value

        Entry_name = value[2]
        open_app()

    def open_app():

        global Entry_group_name, Entry_name

        with open("memory.txt", "w", encoding="utf-8") as f:

            f.write((str(Entry_group_name) + '\n'))
            f.write((str(Entry_name) + '\n'))
            f.write(str(score))

        check_time()

    def question_name():

        global value, Entry_group_name

        canvas.delete("all")

        Entry_group_name = Entry_group_name.get()

        if Entry_group_name in list_name:

            value = list_name[Entry_group_name]

            if len(value) == 1:

                button_group_name_1 = tk.Label(
                    app,
                    text=str(value[0]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_1.bind(
                    "<Button-1>",
                    lambda e: create_name_1()
                )

                label_group_name = tk.Label(
                    app,
                    text='Please select your name.',
                    font=('Times New Roman', 20, "bold"),
                    fg="white",
                    bg="#2a2c45"
                )

                canvas.create_window(
                    475, 260,
                    window=label_group_name,
                    anchor="center"
                )

                canvas.create_window(
                    475, 340,
                    window=button_group_name_1,
                    width=400,
                    height=60,
                    anchor="center"
                )

            elif len(value) == 2:

                button_group_name_1 = tk.Label(
                    app,
                    text=str(value[0]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_1.bind(
                    "<Button-1>",
                    lambda e: create_name_1()
                )

                button_group_name_2 = tk.Label(
                    app,
                    text=str(value[1]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_2.bind(
                    "<Button-1>",
                    lambda e: create_name_2()
                )

                label_group_name = tk.Label(
                    app,
                    text='Please enter your name.',
                    font=('Times New Roman', 20, "bold"),
                    fg="white",
                    bg="#2a2c45"
                )

                canvas.create_window(
                    475, 220,
                    window=label_group_name,
                    anchor="center"
                )

                canvas.create_window(
                    475, 300,
                    window=button_group_name_1,
                    width=400,
                    height=60,
                    anchor="center"
                )

                canvas.create_window(
                    475, 380,
                    window=button_group_name_2,
                    width=400,
                    height=60,
                    anchor="center"
                )

            else:

                button_group_name_1 = tk.Label(
                    app,
                    text=str(value[0]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_1.bind(
                    "<Button-1>",
                    lambda e: create_name_1()
                )

                button_group_name_2 = tk.Label(
                    app,
                    text=str(value[1]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_2.bind(
                    "<Button-1>",
                    lambda e: create_name_2()
                )

                button_group_name_3 = tk.Label(
                    app,
                    text=str(value[2]),
                    bg="white",
                    fg="black",
                    font=("Times New Roman", 15, "bold"),
                    padx=20,
                    pady=10,
                    bd=2,
                    relief="raised"
                )

                button_group_name_3.bind(
                    "<Button-1>",
                    lambda e: create_name_3()
                )

                label_group_name = tk.Label(
                    app,
                    text='Please select your name.',
                    font=('Times New Roman', 20, "bold"),
                    fg="white",
                    bg="#2a2c45"
                )

                canvas.create_window(
                    475, 180,
                    window=label_group_name,
                    anchor="center"
                )

                canvas.create_window(
                    475, 260,
                    window=button_group_name_1,
                    width=400,
                    height=60,
                    anchor="center"
                )

                canvas.create_window(
                    475, 340,
                    window=button_group_name_2,
                    width=400,
                    height=60,
                    anchor="center"
                )

                canvas.create_window(
                    475, 420,
                    window=button_group_name_3,
                    width=400,
                    height=60,
                    anchor="center"
                )

        else:

            question_group_name('The entered group name is invalid.')

    def question_group_name(error=''):

        global Entry_group_name

        canvas.delete("all")

        label_group_name = tk.Label(
            app,
            text=f'{str(error)} Please enter your group name.',
            font=('Times New Roman', 20, "bold"),
            fg="white",
            bg="#2a2c45"
        )

        Entry_group_name = tk.Entry(
            app,
            font=('Times New Roman', 20, "bold"),
            bd=2,
            fg="white",
            bg="gray",
            justify="center"
        )

        button_group_name = tk.Label(
            app,
            text="Save",
            bg="white",
            fg="black",
            font=("Times New Roman", 15, "bold"),
            padx=20,
            pady=10,
            bd=2,
            relief="raised"
        )

        button_group_name.bind(
            "<Button-1>",
            lambda e: question_name()
        )

        canvas.create_window(
            475, 220,
            window=label_group_name,
            anchor="center"
        )

        canvas.create_window(
            475, 300,
            window=Entry_group_name,
            anchor="center",
            width=400,
            height=65
        )

        canvas.create_window(
            475, 380,
            window=button_group_name,
            anchor="center",
            width=120,
            height=55
        )

    if os.path.exists("memory.txt"):

        def remove_account():

            os.remove("memory.txt")
            question_group_name()

        with open("memory.txt", "r", encoding="utf-8") as f:

            Entry_group_name, Entry_name, score = (
                f.read()
            ).split("\n")

        label_question = tk.Label(
            app,
            text=f'Would you like to delete your data and start over?',
            font=('Times New Roman', 20, 'bold'),
            fg="white",
            bg="#2a2c45"
        )

        button_1 = tk.Label(
            app,
            text='No',
            bg="white",
            fg="black",
            font=("Times New Roman", 15, "bold"),
            padx=20,
            pady=10,
            bd=2,
            relief="raised"
        )

        button_1.bind(
            "<Button-1>",
            lambda e: check_time()
        )

        button_2 = tk.Label(
            app,
            text='Yes',
            bg="white",
            fg="black",
            font=("Times New Roman", 15, "bold"),
            padx=20,
            pady=10,
            bd=2,
            relief="raised"
        )

        button_2.bind(
            "<Button-1>",
            lambda e: remove_account()
        )

        canvas.create_window(
            400, 340,
            window=button_1,
            width=120,
            height=60,
            anchor="center"
        )

        canvas.create_window(
            550, 340,
            window=button_2,
            width=120,
            height=60,
            anchor="center"
        )

        canvas.create_window(
            475, 260,
            window=label_question,
            anchor="center"
        )

    else:

        question_group_name()

    app.mainloop()


subscription_run()