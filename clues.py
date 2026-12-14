import tkinter as tk
from PIL import ImageTk, Image
from datetime import datetime
import re
from word_guess import word_guess_run

def end_time(app, canvas, label_score):

    now = datetime.now().strftime("%H:%M:%S")
    time_now = datetime.strptime(now, "%H:%M:%S")
    time = datetime.strptime("15:39:10", "%H:%M:%S")

    t = time - time_now

    if time_now > time:

        word_guess_run(app, canvas, label_score)

    elif time_now <= time:

        label_time = tk.Label(app, text=f"{t}", font=("Mj_Sina Drip", 15)\
                    , fg="black", bg="white",bd=2, relief="ridge")

        canvas.create_window(190, 45, window=label_time, anchor="center", width=85, height=35)

        canvas.after(1000, lambda : end_time(app, canvas, label_score))

def clues_run(app, canvas, label_score):

    def create_question(n, question_memory):

        def save_option(n):

            answer = [[1, 1], [2, 2], [3, 4], [4, 1], [2, 3]]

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

            with open ('question_memory.txt', 'a') as f:

                f.write(str(n))

            with open("option_memory.txt", "w") as f:

                f.write('0')

            second_image()

        def create_memory_option(m, option, question_number, question_next_number, count):

            if m == 1:

                with open('option_memory.txt', 'a') as f:

                    f.write(str(option))

            else:

                with open('option_memory.txt', 'a') as f:

                    option = option + 4
                    f.write(str(option))

            question(n, 3 - m, question_next_number, question_number, count)

        def second_image_and_reset():

            with open('option_memory.txt', 'w') as f:
                f.write('0')

            second_image()


        def question(n, m, question_number, question_next_number, count=0):

            my_answer = [
                [
                    ['گزینه ۱ سوال ۱ پوشه ۱', 'گزینه ۲ سوال ۱ پوشه ۱', 'گزینه ۳ سوال ۱ پوشه ۱', 'گزینه ۴ سوال ۱ پوشه ۱']
                    , ['گزینه ۱ سوال ۲ پوشه ۱', 'گزینه ۲ سوال ۲ پوشه ۱', 'گزینه ۳ سوال ۲ پوشه ۱', 'گزینه ۴ سوال ۲ پوشه ۱']
                ], [
                    ['گزینه ۱ سوال ۱ پوشه ۲', 'گزینه ۲ سوال ۱ پوشه ۲', 'گزینه ۳ سوال ۱ پوشه ۲', 'گزینه ۴ سوال ۱ پوشه ۲']
                    , ['گزینه ۱ سوال ۲ پوشه ۲', 'گزینه ۲ سوال ۲ پوشه ۲', 'گزینه ۳ سوال ۲ پوشه ۲', 'گزینه ۴ سوال ۲ پوشه ۲']
                ], [
                    ['گزینه ۱ سوال ۱ پوشه ۳', 'گزینه ۲ سوال ۱ پوشه ۳', 'گزینه ۳ سوال ۱ پوشه ۳', 'گزینه ۴ سوال ۱ پوشه ۳']
                    , ['گزینه ۱ سوال ۲ پوشه ۳', 'گزینه ۲ سوال ۲ پوشه ۳', 'گزینه ۳ سوال ۲ پوشه ۳', 'گزینه ۴ سوال ۲ پوشه ۳']
                ], [
                    ['گزینه ۱ سوال ۱ پوشه ۴', 'گزینه ۲ سوال ۱ پوشه ۴', 'گزینه ۳ سوال ۱ پوشه ۴', 'گزینه ۴ سوال ۱ پوشه ۴']
                    , ['گزینه ۱ سوال ۲ پوشه ۴', 'گزینه ۲ سوال ۲ پوشه ۴', 'گزینه ۳ سوال ۲ پوشه ۴', 'گزینه ۴ سوال ۲ پوشه ۴']
                ], [
                    ['گزینه ۱ سوال ۱ پوشه ۵', 'گزینه ۲ سوال ۱ پوشه ۵', 'گزینه ۳ سوال ۱ پوشه ۵', 'گزینه ۴ سوال ۱ پوشه ۵']
                    , ['گزینه ۱ سوال ۲ پوشه ۵', 'گزینه ۲ سوال ۲ پوشه ۵', 'گزینه ۳ سوال ۲ پوشه ۵', 'گزینه ۴ سوال ۲ پوشه ۵']
                ]
            ]

            my_question = [
                ['یک', 'یک و نیم']
                , ['دو', 'دو و نیم']
                , ['سه', 'سه و نیم']
                , ['چهار', 'چهار و نیم']
                , ['پنج', 'پنج و نیم']
            ]

            label_question = tk.Label(app, text=my_question[n - 1][m - 1]\
                        , font=("Mj_Sina Drip", 15), fg="black", bg="#eaf2ff", bd=5, relief="ridge")

            canvas.create_window(475, 217, window=label_question\
                        , anchor="center", width=850, height=240, tags="delete")

            button_option_1 = tk.Label(app, text=my_answer[n - 1][m - 1][0]\
                        , font=("Mj_Sina Drip", 13), fg="black", bg="white", bd=2, relief="raised")

            button_option_1.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , create_memory_option(m, 1, question_next_number, question_number, count + 1)))

            canvas.create_window(690, 385, window=button_option_1\
                        , anchor="center", tags="delete", width=420, height=59)

            button_option_2 = tk.Label(app, text=my_answer[n - 1][m - 1][1]\
                        , font=("Mj_Sina Drip", 13), fg="black", bg="white", bd=2, relief="raised")

            button_option_2.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , create_memory_option(m, 2, question_next_number, question_number, count + 1)))

            canvas.create_window(260, 385, window=button_option_2\
                        , anchor="center", tags="delete", width=420, height=59)

            button_option_3 = tk.Label(app, text=my_answer[n - 1][m - 1][2]\
                        , font=("Mj_Sina Drip", 13), fg="black", bg="white", bd=2, relief="raised")

            button_option_3.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , create_memory_option(m, 3, question_next_number, question_number, count + 1)))

            canvas.create_window(690, 456, window=button_option_3\
                        , anchor="center", tags="delete", width=420, height=59)

            button_option_4 = tk.Label(app, text=my_answer[n - 1][m - 1][3]\
                        , font=("Mj_Sina Drip", 13), fg="black", bg="white", bd=2, relief="raised")

            button_option_4.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , create_memory_option(m, 4, question_next_number, question_number, count + 1)))

            canvas.create_window(260, 456, window=button_option_4\
                        , anchor="center", tags="delete", width=420, height=59)

            if count == 0:

                button_exit = tk.Label(app, text='خروج', font=("Mj_Sina Drip", 15)\
                            , fg="black", bg="white", bd=2, relief="raised")

                button_exit.bind("<Button-1>", lambda e: (canvas.delete("delete"), second_image_and_reset()))

                canvas.create_window(176, 544, window=button_exit\
                            , anchor="center", tags="delete", width=290, height=50)

                button_save = tk.Label(app, text="ثبت جواب ها", font=("Mj_Sina Drip", 15)\
                            , fg="black", bg="white", bd=2, relief="raised")

                button_save.bind("<Button-1>", lambda e: (canvas.delete("delete"), save_option(n)))

                canvas.create_window(475, 544, window=button_save
                            , anchor="center", tags="delete", width=290, height=50)

                button_save = tk.Label(app, text=question_number, font=("Mj_Sina Drip", 15)\
                            , fg="black", bg="white", bd=2, relief="raised")

                button_save.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                            , question(n, 3 - m, question_next_number, question_number)))

                canvas.create_window(774, 544, window=button_save\
                            , anchor="center", tags="delete", width=290, height=50)

            elif count == 1:

                button_exit = tk.Label(app, text='خروج', font=("Mj_Sina Drip", 15)\
                            , fg="black", bg="white", bd=2, relief="raised")

                button_exit.bind("<Button-1>", lambda e: (canvas.delete("delete"), second_image_and_reset()))

                canvas.create_window(251, 544, window=button_exit\
                            , anchor="center", tags="delete", width=438, height=50)

                button_save = tk.Label(app, text="ثبت جواب ها", font=("Mj_Sina Drip", 15)\
                            , fg="black", bg="white", bd=2, relief="raised")

                button_save.bind("<Button-1>", lambda e: (canvas.delete("delete"), save_option(n)))

                canvas.create_window(698, 544, window=button_save\
                            , anchor="center", tags="delete", width=438, height=50)

            else:

                canvas.delete("delete")
                save_option(n)

        if bool(re.search(str(n), question_memory)) == True:

            label_not = tk.Label(app, text='شما دیگر نمی توانید وارد این صفحه شوید'\
                        , font=("Mj_Sina Drip", 30), bg='#2a2c45', fg="white")

            canvas.create_window(475, 300, window=label_not, anchor="center", tags="delete")

            button_exit = tk.Label(app, text='خروج', font=("Mj_Sina Drip", 15)\
                        , bd=2, relief="raised", fg="black", bg="white")

            button_exit.bind("<Button-1>", lambda e: (canvas.delete("delete"), second_image()))

            canvas.create_window(475, 544, window=button_exit\
                        , anchor="center", width=885, height=50, tags="delete")

        else:

            my_list = ['سلام و درود و بخیر', '2', '3', '4', '5']

            Image_for_text = ImageTk.PhotoImage(Image.open("Image/background_for_text.png"))
            canvas.image_page = Image_for_text

            label_clues = tk.Label(app, text=my_list[n-1], image=Image_for_text, font=("Mj_Sina Drip", 15)\
                        , fg="black", bg="#eaf2ff", bd=5, relief="ridge", compound="center")

            button_first_question = tk.Label(app, text='سوال اول'\
                        , font=("Mj_Sina Drip", 15), bd=2, fg="black", bg="white", relief="raised")

            button_first_question.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , question(n, 1, 'سوال دوم', 'سوال اول')))

            button_exit = tk.Label(app, text='خروج', font=("Mj_Sina Drip", 15)\
                        , bd=2, relief="raised", fg="black", bg="white")

            button_exit.bind("<Button-1>", lambda e: (canvas.delete("delete"), second_image()))

            button_second_question = tk.Label(app, text='سوال دوم'\
                        , font=("Mj_Sina Drip", 15), bd=2, relief="raised", fg="black", bg="white")

            button_second_question.bind("<Button-1>", lambda e: (canvas.delete("delete")\
                        , question(n, 2, 'سوال اول', 'سوال دوم')))

            canvas.create_window(774, 544, window=button_first_question\
                        , anchor="center", width=290, height=50, tags="delete")

            canvas.create_window(475, 544, window=button_exit, anchor="center", width=290, height=50, tags="delete")

            canvas.create_window(176, 544, window=button_second_question\
                        , anchor="center", width=290, height=50, tags="delete")

            canvas.create_window(475, 295, window=label_clues, anchor="center", width=850, height=400, tags="delete")


    def second_image():

        def print_rules():
            Image_for_text = ImageTk.PhotoImage(Image.open("Image/background_for_text.png"))
            canvas.image_page = Image_for_text

            label_print_rules = tk.Label(app,
                                         text="سلام به بخش قوانین خوش‌امدید\nدر این بخش خودتان باید وارد بخش مشاهدات شوید و جزئیات را بخوانید\nو بدانید که زمان کم است",
                                         image=Image_for_text, font=("Mj_Sina Drip", 13), fg="black", bg="#eaf2ff", bd=2, relief="ridge", compound='center')

            canvas.create_window(475, 295, window=label_print_rules, anchor="center", width=850, height=400, tags="delete")

            button_exit = tk.Label(app, text='بازگشت', font=("Mj_Sina Drip", 15)\
                        , bd=2, relief="raised", fg="black", bg="white")

            button_exit.bind("<Button-1>", lambda e: (canvas.delete("delete"), second_image()))

            canvas.create_window(475, 544, window=button_exit\
                        , anchor="center", width=885, height=50, tags="delete")

        canvas.delete("delete")
        with open("question_memory.txt", "r") as f:

            question_memory = f.read()

        folder_page_1 = ImageTk.PhotoImage(Image.open(f"Image/folder_1.png").resize((150, 150)))
        folder_page_2 = ImageTk.PhotoImage(Image.open(f"Image/folder_2.png").resize((150, 150)))
        folder_page_3 = ImageTk.PhotoImage(Image.open(f"Image/folder_3.png").resize((150, 150)))
        folder_page_4 = ImageTk.PhotoImage(Image.open(f"Image/folder_4.png").resize((150, 150)))
        folder_page_5 = ImageTk.PhotoImage(Image.open(f"Image/folder_5.png").resize((150, 150)))

        canvas.images = [folder_page_1, folder_page_2, folder_page_3, folder_page_4, folder_page_5]

        folder_1 = canvas.create_image(612, 200, image=folder_page_1, anchor="center", tags="delete")

        canvas.tag_bind(folder_1, "<Button-1>", lambda e: \
                    (canvas.delete("delete"), create_question(1, question_memory)))

        folder_2 = canvas.create_image(337, 200, image=folder_page_2, anchor="center", tags="delete")

        canvas.tag_bind(folder_2, "<Button-1>", lambda e: \
                    (canvas.delete("delete"), create_question(2, question_memory)))

        folder_3 = canvas.create_image(750, 400, image=folder_page_3, anchor="center", tags="delete")

        canvas.tag_bind(folder_3, "<Button-1>", lambda e: \
                    (canvas.delete("delete"), create_question(3, question_memory)))

        folder_4 = canvas.create_image(475, 400, image=folder_page_4, anchor="center", tags="delete")

        canvas.tag_bind(folder_4, "<Button-1>", lambda e: \
                    (canvas.delete("delete"), create_question(4, question_memory)))

        folder_5 = canvas.create_image(200, 400, image=folder_page_5, anchor="center", tags="delete")

        canvas.tag_bind(folder_5, "<Button-1>", lambda e: \
                    (canvas.delete("delete"), create_question(5, question_memory)))

        button_rules = tk.Label(app, text="قوانین", font=("Mj_Sina Drip", 16), fg="black", bg="white", bd=2, relief="raised")

        button_rules.bind("<Button-1>", lambda e: \
                    (canvas.delete("delete"), print_rules()))

        canvas.create_window(475, 541, window=button_rules, anchor="center", width=889, height=55, tags="delete")

        canvas.after(0, lambda : end_time(app, canvas, label_score))

    second_image()