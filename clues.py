import tkinter as tk
from PIL import ImageTk, Image
from datetime import datetime
import re
from word_guess import word_guess_run


def end_time(app, canvas, label_score):

    now = datetime.now().strftime("%H:%M:%S")
    time_now = datetime.strptime(now, "%H:%M:%S")
    time = datetime.strptime("9:27:10", "%H:%M:%S")

    t = time - time_now

    if time_now > time:

        word_guess_run(app, canvas, label_score)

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
            lambda: end_time(app, canvas, label_score)
        )


def clues_run(app, canvas, label_score):

    def create_question(n, question_memory):

        def save_option(n):

            answer = [
                [2, 2],
                [3, 2],
                [2, 4],
                [3, 3],
                [3, 3]
            ]

            with open("option_memory.txt", "r") as f:

                x = f.read()

            with open("memory.txt", "r") as f:

                group_name, name, score = f.read().split('\n')
                score = int(score)

            if bool(re.search((str(answer[n-1][0])), str(x))) == True:

                score += 30

            if bool(re.search(str(int(answer[n-1][1])+4), str(x))) == True:

                score += 30

            label_score.config(text=str(score))

            with open('memory.txt', 'w') as f:

                f.write(group_name + '\n' + name + '\n' + str(score))

            with open('question_memory.txt', 'a') as f:

                f.write(str(n))

            with open("option_memory.txt", "w") as f:

                f.write('0')

            second_image()

        def create_memory_option(
            m, option, question_number,
            question_next_number, count
        ):

            if m == 1:

                with open('option_memory.txt', 'a') as f:

                    f.write(str(option))

            else:

                with open('option_memory.txt', 'a') as f:

                    option = option + 4
                    f.write(str(option))

            question(
                n, 3 - m, question_next_number,
                question_number, count
            )

        def second_image_and_reset():

            with open('option_memory.txt', 'w') as f:
                f.write('0')

            second_image()

        def question(
            n, m, question_number,
            question_next_number, count=0
        ):

            my_question = [
                [
                    'What is the capital of France?',
                    'Which planet is known as the Red Planet?'
                ],
                [
                    'What is the chemical symbol for water?',
                    'How many sides does a hexagon have?'
                ],
                [
                    'Who wrote "Romeo and Juliet"?',
                    'What is the largest ocean on Earth?'
                ],
                [
                    'Which gas do plants absorb from the atmosphere?',
                    'What is the square root of 144?'
                ],
                [
                    'Which animal is known as the King of the Jungle?',
                    'How many continents are there on Earth?'
                ]
            ]

            my_answer = [
                [
                    ['London', 'Paris', 'Rome', 'Berlin'],
                    ['Venus', 'Mars', 'Jupiter', 'Saturn']
                ],
                [
                    ['CO2', 'O2', 'H2O', 'NaCl'],
                    ['Five', 'Six', 'Seven', 'Eight']
                ],
                [
                    [
                        'Charles Dickens',
                        'William Shakespeare',
                        'Mark Twain',
                        'Jane Austen'
                    ],
                    [
                        'Atlantic Ocean',
                        'Indian Ocean',
                        'Arctic Ocean',
                        'Pacific Ocean'
                    ]
                ],
                [
                    ['Oxygen', 'Nitrogen', 'Carbon Dioxide', 'Hydrogen'],
                    ['10', '11', '12', '14']
                ],
                [
                    ['Tiger', 'Elephant', 'Lion', 'Wolf'],
                    ['Five', 'Six', 'Seven', 'Eight']
                ]
            ]

            label_question = tk.Label(
                app,
                text=my_question[n - 1][m - 1],
                font=("Times New Roman", 15, "bold"),
                fg="black",
                bg="#eaf2ff",
                bd=5,
                relief="ridge"
            )

            canvas.create_window(
                475, 217,
                window=label_question,
                anchor="center",
                width=850,
                height=240,
                tags="delete"
            )

            button_option_1 = tk.Label(
                app,
                text=my_answer[n - 1][m - 1][0],
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_option_1.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    create_memory_option(
                        m, 1, question_next_number,
                        question_number, count + 1
                    )
                )
            )

            canvas.create_window(
                690, 385,
                window=button_option_1,
                anchor="center",
                tags="delete",
                width=420,
                height=59
            )

            button_option_2 = tk.Label(
                app,
                text=my_answer[n - 1][m - 1][1],
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_option_2.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    create_memory_option(
                        m, 2, question_next_number,
                        question_number, count + 1
                    )
                )
            )

            canvas.create_window(
                260, 385,
                window=button_option_2,
                anchor="center",
                tags="delete",
                width=420,
                height=59
            )

            button_option_3 = tk.Label(
                app,
                text=my_answer[n - 1][m - 1][2],
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_option_3.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    create_memory_option(
                        m, 3, question_next_number,
                        question_number, count + 1
                    )
                )
            )

            canvas.create_window(
                690, 456,
                window=button_option_3,
                anchor="center",
                tags="delete",
                width=420,
                height=59
            )

            button_option_4 = tk.Label(
                app,
                text=my_answer[n - 1][m - 1][3],
                font=("Times New Roman", 13, "bold"),
                fg="black",
                bg="white",
                bd=2,
                relief="raised"
            )

            button_option_4.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    create_memory_option(
                        m, 4, question_next_number,
                        question_number, count + 1
                    )
                )
            )

            canvas.create_window(
                260, 456,
                window=button_option_4,
                anchor="center",
                tags="delete",
                width=420,
                height=59
            )

            if count == 0:

                button_exit = tk.Label(
                    app,
                    text='Exit',
                    font=("Times New Roman", 15, "bold"),
                    fg="black",
                    bg="white",
                    bd=2,
                    relief="raised"
                )

                button_exit.bind(
                    "<Button-1>",
                    lambda e: (
                        canvas.delete("delete"),
                        second_image_and_reset()
                    )
                )

                canvas.create_window(
                    176, 544,
                    window=button_exit,
                    anchor="center",
                    tags="delete",
                    width=290,
                    height=50
                )

                button_save = tk.Label(
                    app,
                    text="Submit Answers",
                    font=("Times New Roman", 15, "bold"),
                    fg="black",
                    bg="white",
                    bd=2,
                    relief="raised"
                )

                button_save.bind(
                    "<Button-1>",
                    lambda e: (
                        canvas.delete("delete"),
                        save_option(n)
                    )
                )

                canvas.create_window(
                    475, 544,
                    window=button_save,
                    anchor="center",
                    tags="delete",
                    width=290,
                    height=50
                )

                button_save = tk.Label(
                    app,
                    text=question_number,
                    font=("Times New Roman", 15, "bold"),
                    fg="black",
                    bg="white",
                    bd=2,
                    relief="raised"
                )

                button_save.bind(
                    "<Button-1>",
                    lambda e: (
                        canvas.delete("delete"),
                        question(
                            n, 3 - m, question_next_number,
                            question_number
                        )
                    )
                )

                canvas.create_window(
                    774, 544,
                    window=button_save,
                    anchor="center",
                    tags="delete",
                    width=290,
                    height=50
                )

            elif count == 1:

                button_exit = tk.Label(
                    app,
                    text='Exit',
                    font=("Times New Roman", 15, "bold"),
                    fg="black",
                    bg="white",
                    bd=2,
                    relief="raised"
                )

                button_exit.bind(
                    "<Button-1>",
                    lambda e: (
                        canvas.delete("delete"),
                        second_image_and_reset()
                    )
                )

                canvas.create_window(
                    251, 544,
                    window=button_exit,
                    anchor="center",
                    tags="delete",
                    width=438,
                    height=50
                )

                button_save = tk.Label(
                    app,
                    text="Submit Answers",
                    font=("Times New Roman", 15, "bold"),
                    fg="black",
                    bg="white",
                    bd=2,
                    relief="raised"
                )

                button_save.bind(
                    "<Button-1>",
                    lambda e: (
                        canvas.delete("delete"),
                        save_option(n)
                    )
                )

                canvas.create_window(
                    698, 544,
                    window=button_save,
                    anchor="center",
                    tags="delete",
                    width=438,
                    height=50
                )

            else:

                canvas.delete("delete")
                save_option(n)

        if bool(re.search(str(n), question_memory)) == True:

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
                    second_image()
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
                'France is a country in Western Europe.\n'
                'Its capital city is famous for the Eiffel Tower.\n'
                'In our solar system, planets have different colors and characteristics.\n'
                'Mars is often called the Red Planet because of its reddish appearance.',

                'Water is a chemical compound made of hydrogen and oxygen.\n'
                'Its chemical formula is H2O.\n'
                'In geometry, polygons are named according to the number of their sides.\n'
                'A hexagon is a polygon with six sides.',

                'William Shakespeare was a famous English playwright who wrote many well-known plays, including Romeo and Juliet.\n'
                'Earth has several oceans, and the Pacific Ocean is the largest of them.',

                'Plants absorb carbon dioxide from the atmosphere during photosynthesis.\n'
                'In mathematics, square roots are numbers that produce a given number when multiplied by themselves.\n'
                'For example, 12 multiplied by 12 equals 144.',

                'Lions are large wild cats often called the kings of the jungle.\n'
                'Earth is divided into seven continents, each with its own geography, cultures, and natural features.'
            ]

            Image_for_text = ImageTk.PhotoImage(
                Image.open("Image/background_for_text.png")
            )

            canvas.image_page = Image_for_text

            label_clues = tk.Label(
                app,
                text=my_list[n-1],
                image=Image_for_text,
                font=("Times New Roman", 15, "bold"),
                fg="black",
                bg="#eaf2ff",
                bd=5,
                relief="ridge",
                compound="center"
            )

            button_first_question = tk.Label(
                app,
                text='Question 1',
                font=("Times New Roman", 15, "bold"),
                bd=2,
                fg="black",
                bg="white",
                relief="raised"
            )

            button_first_question.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    question(n, 1, 'Question 2', 'Question 1')
                )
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
                    second_image()
                )
            )

            button_second_question = tk.Label(
                app,
                text='Question 2',
                font=("Times New Roman", 15, "bold"),
                bd=2,
                relief="raised",
                fg="black",
                bg="white"
            )

            button_second_question.bind(
                "<Button-1>",
                lambda e: (
                    canvas.delete("delete"),
                    question(n, 2, 'Question 1', 'Question 2')
                )
            )

            canvas.create_window(
                774, 544,
                window=button_first_question,
                anchor="center",
                width=290,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                475, 544,
                window=button_exit,
                anchor="center",
                width=290,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                176, 544,
                window=button_second_question,
                anchor="center",
                width=290,
                height=50,
                tags="delete"
            )

            canvas.create_window(
                475, 295,
                window=label_clues,
                anchor="center",
                width=850,
                height=400,
                tags="delete"
            )

    def second_image():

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
                    second_image()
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

        canvas.delete("delete")

        with open("question_memory.txt", "r") as f:

            question_memory = f.read()

        folder_page_1 = ImageTk.PhotoImage(
            Image.open(f"Image/folder_1.png").resize((150, 150))
        )

        folder_page_2 = ImageTk.PhotoImage(
            Image.open(f"Image/folder_2.png").resize((150, 150))
        )

        folder_page_3 = ImageTk.PhotoImage(
            Image.open(f"Image/folder_3.png").resize((150, 150))
        )

        folder_page_4 = ImageTk.PhotoImage(
            Image.open(f"Image/folder_4.png").resize((150, 150))
        )

        folder_page_5 = ImageTk.PhotoImage(
            Image.open(f"Image/folder_5.png").resize((150, 150))
        )

        canvas.images = [
            folder_page_1,
            folder_page_2,
            folder_page_3,
            folder_page_4,
            folder_page_5
        ]

        folder_1 = canvas.create_image(
            612, 200,
            image=folder_page_1,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            folder_1,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                create_question(1, question_memory)
            )
        )

        folder_2 = canvas.create_image(
            337, 200,
            image=folder_page_2,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            folder_2,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                create_question(2, question_memory)
            )
        )

        folder_3 = canvas.create_image(
            750, 400,
            image=folder_page_3,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            folder_3,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                create_question(3, question_memory)
            )
        )

        folder_4 = canvas.create_image(
            475, 400,
            image=folder_page_4,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            folder_4,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                create_question(4, question_memory)
            )
        )

        folder_5 = canvas.create_image(
            200, 400,
            image=folder_page_5,
            anchor="center",
            tags="delete"
        )

        canvas.tag_bind(
            folder_5,
            "<Button-1>",
            lambda e: (
                canvas.delete("delete"),
                create_question(5, question_memory)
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

        canvas.after(
            0,
            lambda: end_time(app, canvas, label_score)
        )

    second_image()