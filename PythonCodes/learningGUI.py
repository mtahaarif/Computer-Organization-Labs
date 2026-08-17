# from tkinter import *
import tkinter
# from tkinter import *
# import tkinter.font as font
# import customtkinter  # <- import the CustomTkinter module
# import time
# import sys
# import pytz
# import math
from tkinter import *
# from plyer import notification
# from tkinter import messagebox
# from PIL import Image, ImageTk
# import time
# import tkinter as tk
# from datetime import datetime
# import os
# import turtle


def worldCLock():
    wrldClockWin = Toplevel(root_tk)
    wrldClockWin.title("You asked for it")
    wrldClockWin.geometry("1280x720")
    space = 42
    message = Label(wrldClockWin, text="Goodbye", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message.place(x=640, y=20)
    message1 = Label(wrldClockWin, text="Nigger", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message1.place(x=640, y=20 + (1 * space))
    message2 = Label(wrldClockWin, text="Back", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message2.place(x=640, y=20 + (2 * space))
    message3 = Label(wrldClockWin, text="To", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message3.place(x=640, y=20 + (3 * space))
    message4 = Label(wrldClockWin, text="The", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message4.place(x=640, y=20 + (4 * space))
    message5 = Label(wrldClockWin, text="Lobby", fg='black', bg='#958F8F', font=("Fira", 25), anchor=CENTER)
    message5.place(x=640, y=20 + (5 * space))

    button1 = Button(wrldClockWin, text='Exit', bd='2', bg='#958F8F', font=('Fira', 27), command=close, anchor = CENTER)
    button1.place(x=640, y=20 + (7 * space))

    wrldClockWin.mainloop()

def close():
    exit (0)

root_tk = tkinter.Tk()  # create the Tk window like you normally do
root_tk.geometry("1280x720")
root_tk.title("Here Blud")

button = Button(root_tk, text='You wanna go?', bd='2', bg='#958F8F', font=('Bahnschrift', 27), command=worldCLock)
button.place(x=640, y=360)

root_tk.mainloop()
