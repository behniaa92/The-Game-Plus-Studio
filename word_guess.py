import tkinter as tk
from PIL import ImageTk, Image
from datetime import datetime
import re
from print_by import print_by_run


def end_time(app, canvas):

    now = datetime.now().strftime("%H:%M:%S")
    time_now = datetime.strptime(now, "%H:%M:%S")
    time = datetime.strptime("9:58:15", "%H:%M:%S")

    t = time - time_now

    if time_now > time:

        print_by_run(canvas, app)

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
            height=35
        )

        canvas.after(
            1000,
            lambda: end_time(app, canvas)
        )


def word_guess_run(app, canvas, label_score):

    canvas.delete("delete")

    def open_question(n, m):

        def check(entry_question, my_list):

            if len(entry_question.get()) not in [0, 1, 2, 3]:

                if bool(
                    re.search(
                        entry_question.get().upper(),
                        my_list.upper()
                    )
                ) == True:

                    with open('memory.txt', 'r') as f:

                        group_name, name, score = f.read().split("\n")

                    score = int(score)
                    score += 50
                    label_score.config(text=str(score))

                    with open('memory.txt', 'w') as f:

                        f.write(
                            group_name + '\n' + name + '\n' + str(score)
                        )

                    with open('question_memory.txt', 'a') as f:

                        f.write(n)

                    third_page()

                else:

                    with open('memory.txt', 'r') as f:

                        group_name, name, score = f.read().split("\n")

                    score = int(score)
                    score -= 10
                    label_score.config(text=str(score))

                    with open('memory.txt', 'w') as f:

                        f.write(
                            group_name + '\n' + name + '\n' + str(score)
                        )

                    open_question(n, m)

            else:

                open_question(n, m)

        with open("question_memory.txt", "r") as f:

            x = f.read()

        if bool(re.search(n, str(x))) == True:

            label_not = tk.Label(
                app,
                text='You can no longer access this page.',
                font=("Times New Roman", 30, "bold"),
                bg='#2a2c45',
                fg="white"
            )

            canvas.create_window(
                475, 300,
                window=label_not,
                anchor="center",
                tags="delete"
            )

            button_exit = tk.Label(
                app,
                text='Exit',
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
                    third_page()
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

        else:

            my_list = [
                ['What has keys but cannot open locks?', 'Piano'],
                [
                    'What has a face and two hands but no arms or legs?',
                    'Clock'
                ],
                ['What gets wetter the more it dries?', 'Towel'],
                ['What has a neck but no head?', 'Bottle'],
                ['What has one eye but cannot see?', 'Needle'],
                ['What has many teeth but cannot bite?', 'Comb'],
                [
                    'What has four legs in the morning, two legs at noon, '
                    'and three legs in the evening?',
                    'Human'
                ],
                ['What has words but never speaks?', 'Book'],
                [
                    'What can travel around the world while staying in one corner?',
                    'Stamp'
                ],
                ['What has legs but cannot walk?', 'Table']
            ]

            label_question = tk.Label(
                app,
                text=my_list[m][0],
                font=("Times New Roman", 15, "bold"),
                fg="black",
                bg="#eaf2ff",
                bd=5,
                relief="ridge"
            )

            canvas.create_window(
                475, 232,
                window=label_question,
                anchor="center",
                width=850,
                height=270,
                tags="delete"
            )

            entry_question = tk.Entry(
                app,
                font=('Times New Roman', 15, "bold"),
                bd=2,
                fg="black",
                bg="#e1eaff",
                justify="center"
            )

            button_group_name = tk.Label(
                app,
                text="Check",
                bg="white",
                fg="black",
                font=("Times New Roman", 12, "bold"),
                padx=20,
                pady=10,
                bd=2,
                relief="raised"
            )

            button_group_name.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    check(entry_question, my_list[m][1])
                )
            )

            canvas.create_window(
                475, 405,
                window=entry_question,
                anchor="center",
                width=400,
                height=60,
                tags="delete"
            )

            canvas.create_window(
                475, 475,
                window=button_group_name,
                anchor="center",
                width=120,
                height=50,
                tags="delete"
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
                    third_page()
                )
            )

            canvas.create_window(
                475, 541,
                window=button_exit,
                anchor="center",
                width=889,
                height=55,
                tags="delete"
            )

    def third_page():

        def print_rules():

            label_print_rules = tk.Label(
                app,
                text="ًRules",
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="#eaf2ff",
                bd=2,
                relief="ridge"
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
                    third_page()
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

        canvas.after(
            0,
            lambda: end_time(app, canvas)
        )

        word_guess_page_1 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_1.png").resize((100, 100))
        )

        word_guess_page_2 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_2.png").resize((100, 100))
        )

        word_guess_page_3 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_3.png").resize((100, 100))
        )

        word_guess_page_4 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_4.png").resize((100, 100))
        )

        word_guess_page_5 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_5.png").resize((100, 100))
        )

        word_guess_page_6 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_6.png").resize((100, 100))
        )

        word_guess_page_7 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_7.png").resize((100, 100))
        )

        word_guess_page_8 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_8.png").resize((100, 100))
        )

        word_guess_page_9 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_9.png").resize((100, 100))
        )

        word_guess_page_10 = ImageTk.PhotoImage(
            Image.open(f"Image/word_guess_10.png").resize((100, 100))
        )

        canvas.images = [
            word_guess_page_1,
            word_guess_page_2,
            word_guess_page_3,
            word_guess_page_4,
            word_guess_page_5,
            word_guess_page_6,
            word_guess_page_7,
            word_guess_page_8,
            word_guess_page_9,
            word_guess_page_10
        ]

        word_1 = canvas.create_image(
            810, 190,
            image=word_guess_page_1,
            anchor="center",
            tags="delete"
        )

        word_2 = canvas.create_image(
            645, 190,
            image=word_guess_page_2,
            anchor="center",
            tags="delete"
        )

        word_3 = canvas.create_image(
            480, 190,
            image=word_guess_page_3,
            anchor="center",
            tags="delete"
        )

        word_4 = canvas.create_image(
            315, 190,
            image=word_guess_page_4,
            anchor="center",
            tags="delete"
        )

        word_5 = canvas.create_image(
            150, 190,
            image=word_guess_page_5,
            anchor="center",
            tags="delete"
        )

        word_6 = canvas.create_image(
            810, 360,
            image=word_guess_page_6,
            anchor="center",
            tags="delete"
        )

        word_7 = canvas.create_image(
            645, 360,
            image=word_guess_page_7,
            anchor="center",
            tags="delete"
        )

        word_8 = canvas.create_image(
            480, 360,
            image=word_guess_page_8,
            anchor="center",
            tags="delete"
        )

        word_9 = canvas.create_image(
            315, 360,
            image=word_guess_page_9,
            anchor="center",
            tags="delete"
        )

        word_10 = canvas.create_image(
            150, 360,
            image=word_guess_page_10,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            word_1,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('a', 0)
            )
        )

        canvas.tag_bind(
            word_2,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('b', 1)
            )
        )

        canvas.tag_bind(
            word_3,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('c', 2)
            )
        )

        canvas.tag_bind(
            word_4,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('d', 3)
            )
        )

        canvas.tag_bind(
            word_5,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('e', 4)
            )
        )

        canvas.tag_bind(
            word_6,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('f', 5)
            )
        )

        canvas.tag_bind(
            word_7,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('g', 6)
            )
        )

        canvas.tag_bind(
            word_8,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('h', 7)
            )
        )

        canvas.tag_bind(
            word_9,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('i', 8)
            )
        )

        canvas.tag_bind(
            word_10,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                open_question('j', 9)
            )
        )

        button_rules = tk.Label(
            app,
            text="Rules",
            font=("Times New Roman", 16, "bold"),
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

        canvas.create_window(
            475, 541,
            window=button_rules,
            anchor="center",
            width=889,
            height=55,
            tags="delete"
        )

    third_page()