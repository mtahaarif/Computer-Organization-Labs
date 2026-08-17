from datetime import datetime
import pytz
from tkinter import *
import time

root = Tk()
root.geometry("1280x720")
boundary = 10


def times():
    home = pytz.timezone('Asia/Karachi')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock.config(text=current_time)
    name.config(text="Karachi")

    home1 = pytz.timezone('America/Los_Angeles')
    local_time1 = datetime.now(home1)
    current_time1 = local_time1.strftime("%H:%M:%S")
    clock1.config(text=current_time1)
    name1.config(text="Los Angeles")

    home2 = pytz.timezone('Australia/Melbourne')
    local_time2 = datetime.now(home2)
    current_time2 = local_time2.strftime("%H:%M:%S")
    clock2.config(text=current_time2)
    name2.config(text="Melbourne")

    home3 = pytz.timezone('Europe/London')
    local_time3 = datetime.now(home3)
    current_time3 = local_time3.strftime("%H:%M:%S")
    clock3.config(text=current_time3)
    name3.config(text="London")

    home4 = pytz.timezone('Asia/Dhaka')
    local_time4 = datetime.now(home4)
    current_time4 = local_time4.strftime("%H:%M:%S")
    clock4.config(text=current_time4)
    name4.config(text="Dhaka")

    home5 = pytz.timezone('America/New_York')
    local_time5 = datetime.now(home5)
    current_time5 = local_time5.strftime("%H:%M:%S")
    clock5.config(text=current_time5)
    name5.config(text="New York")

    clock.after(200, times)


clock = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock.place(x=45 + boundary, y=21 + boundary)
name = Label(root, fg='#058D20', font=("montserrat", 17, "bold"))
name.place(x=53 + boundary, y=boundary)
nota = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota.place(x=45 + boundary, y=66 + boundary)

clock1 = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock1.place(x=40 + 5.3 * boundary, y=21 + boundary)
name1 = Label(root, fg='#1A29C6', font=("montserrat", 17, "bold"))
name1.place(x=33 + 5.3 * boundary, y=boundary)
nota1 = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota1.place(x=45 + 5.3 * boundary, y=66 + boundary)

clock2 = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock2.place(x=43 + 9.5 * boundary, y=21 + boundary)
name2 = Label(root, fg='#B9B911', font=("montserrat", 17, "bold"))
name2.place(x=39 + 9.5 * boundary, y=boundary)
nota2 = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota2.place(x=45 + 9.5 * boundary, y=66 + boundary)

clock3 = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock3.place(x=42 + boundary, y=21 + 4 * boundary)
name3 = Label(root, fg='#CC6912', font=("montserrat", 17, "bold"))
name3.place(x=58 + boundary, y=4 * boundary)
nota3 = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota3.place(x=45 + boundary, y=66 + 4 * boundary)

clock4 = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock4.place(x=42 + 5.3 * boundary, y=21 + 4 * boundary)
name4 = Label(root, fg='#BD1712', font=("montserrat", 17, "bold"))
name4.place(x=65 + 5.3 * boundary, y=4 * boundary)
nota4 = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota4.place(x=45 + 5.3 * boundary, y=66 + 4 * boundary)

clock5 = Label(root, fg='#270640', font=("montserrat", 25, "bold"))
clock5.place(x=37 + 9.5 * boundary, y=21 + 4 * boundary)
name5 = Label(root, fg='#058D20', font=("montserrat", 17, "bold"))
name5.place(x=74 + 9.5 * boundary, y=4 * boundary)
nota5 = Label(root, text="Hours : Minutes : Seconds", font=("montserrat", 7, "bold"))
nota5.place(x=45 + 9.5 * boundary, y=66 + 4 * boundary)

times()

root.mainloop()
