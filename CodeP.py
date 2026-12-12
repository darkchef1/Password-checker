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

f = Frame(window, bg='white')
f.pack(pady=20)

#text
Label(f,text='Check how secure your password is',bg='white',fg='#333',font=('Arial',18)).grid(row=0,column=0,columnspan=5,sticky=W)
Label(f,text="maybe a cirtin number will trigger something?",bg='white',font=('Arial',10)).grid(row=1,column=0,columnspan=3,sticky=W,pady=4)

#password checklbox
showit = IntVar()
def show_pw():
    #runs everytime clicked
    if showit.get()==1:
        e.config(show='') #show the normal letters
    else:
        e.config(show='*') #hide
Checkbutton(f,text='show password:',variable=showit,command=show_pw,bg='white',font=('Arial',9)).grid(row=1,column=3,columnspan=2,sticky=E)
    
window.mainloop()