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

# password box and raiting bar
#color changes with rate!!!
box=Frame(f,bg="#cccccc",padx=6,pady=6)
box.grid(row=2,column=0,columnspan=5,sticky=W+E)
txt = StringVar()
e=Entry(box,textvariable=txt,show='*',font=('Arial',14,),width=52,relief=FLAT)
e.pack(fill=X)

#rating bar
rating=Label(box,text='',bg='#cccccc',fg='white',font=('Arial',11,'bold'),pady=6)
rating.pack(fill=X)

#count adn catagoris
count=Label(f,text="0 characters containing:",bg='white',font=('Arial',10,'bold'))
count.grid(row=3,column=0,pady=10,sticky=W)
low_lbl=Label(f,text='lower case',bg='white',fg='#b5b5b5',font=('Arial',9))
low_lbl.grid(row=3,column=1,padx=14)
up_lbl=Label(f,text='upper case',bg='white',fg='#b5b5b5',font=('Arial',9))
up_lbl.grid(row=3,column=2,padx=14)
num_lbl=Label(f,text='numbers',bg='white',fg='#b5b5b5',font=('Arial',9))
num_lbl.grid(row=3,column=3,padx=14)
sym_lbl=Label(f,text='Symbols',bg='white',fg='#b5b5b5',font=('Arial',9))
sym_lbl.grid(row=3,column=4,padx=14)

#crack time + rate
Label(f,text="Time to crack password:",bg='white',font=('Arial',9)).grid(row=4,column=0,columnspan=5,pady=(10,0))
time_lbl=Label(f,text='0 seconds',bg='white',fg='#333',font=('Arial',20),wraplength=600)
time_lbl.grid(row=5,column=0,columnspan=5)
review=Label(f,text='reviwre: type in the box ',bg='white',font=('Arial',9),wraplength=600)
review.grid(row=6,column=0,columnspan=5,pady=4)

#easteregg
going=False #true is shaking
def party(which):
    global going
    if going: return
    going =True

    if which=='67':
        cols=['#ff0000','#ff8800','#ffee00','#00cc44','#aa00ff']
    else:
        cols=['black','#444444','black','#777777']

x=window.winfo_x
y=window.winfo_y

def step(i):
    global going
    if i<30:
        title.config(bg=cols[i%len(cols)])
        window.geometry('+%d+%d'%(x+random.randint(-8,8),y+random.randint(-8,8),y+random.randint(-8.8)))
        going=False
    step(0) #main

#logicc :(
def update(*args):
    pw = txt.get()
    title.config(text="how secure is your password") #reset incase easteregg change

    if len(pw)==1:
        count.config(text="1 character containing:")
    else:
        count.config(text=str(len(pw))+"characters containing:")

window.mainloop()