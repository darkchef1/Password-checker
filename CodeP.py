from tkinter import *
import math
import random

# guass per second acording to google
speed=1000000000
#common password it will flag as imidiatly
common=['password','123456','qwerty','abcde','p4ssw0rd']

#window1
window = Tk()
window.title("How secure is your passwird?")
window.geometry ('760x520') #might change
window.config(bg='gray')

#title
title=Label(window,text="How secure is your password?",bg="#1010F0",font=("Arial Black", 26),pady=18)
title.pack(fill=X)
window.mainloop()