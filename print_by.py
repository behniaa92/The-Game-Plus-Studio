import tkinter as tk

def print_by_run(canvas,app):

    canvas.delete("All", "delete")

    with open('memory.txt', 'r') as f:
        group_name, name, score = f.read().split("\n")

    label_end_score = tk.Label(app,
                text=f"مسابقه به پایان رسید\nامیدوارم مسابقه ی خوبی را رقم زده باشید\nامتیاز شما شد ( {score} )\nهرچه سریع‌تر از صفحه ای که به شما نشان داده شده عکس بگیرید\n و کسی که فکر می کنید که قاتل است را هر چه سریع تر بدهید" \
                , fg="white", bg="#2a2c45", font=("Mj_Sina Drip", 23))
    canvas.create_window(475, 300, window=label_end_score, anchor="center")