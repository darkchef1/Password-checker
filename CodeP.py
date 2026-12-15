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

    x = window.winfo_x()
    y = window.winfo_y()

    def step(i):
        global going
        pw= txt.get().lower()
        #shake inly if triggre is in the box
        if (which == '67' and '67' in pw) or (which == 'sigma' and 'sigma' in pw):
            title.config(bg=cols[i % len(cols)])
            window.geometry('+%d+%d' % (x + random.randint(-8,8), y + random.randint(-8,8)))
            window.after(30, lambda: step(i + 1))
        else:
            #stop
            title.config(bg='#1010f0')
            window.geometry('+%d+%d' % (x,y))
            going=False
    step(0)


#logicc :(
def update(*args):
    pw = txt.get()
    title.config(text="how secure is your password") #reset incase easteregg change

    if len(pw)==1:
        count.config(text="1 character containing:")
    else:
        count.config(text=str(len(pw))+" characters containing:")

    lower=False
    upper=False
    nums=False
    sym=False
    for c in pw:
        if c.islower(): lower=True
        elif c.isupper(): upper=True
        elif c.isdigit(): nums=True
        else: sym=True

    green='#2c9e2c'
    grey='#b5b5b5'
    low_lbl.config(fg=green if lower else grey)
    up_lbl.config(fg=green if upper else grey)
    num_lbl.config(fg=green if nums else grey)
    sym_lbl.config(fg=green if sym else grey)

    if pw=='':
        box.config(bg='#cccccc'); rating.config(text=' ',bg='#cccccc')
        time_lbl.config(text='0 seconds')
        review.config(text='review: type something in the box')
        return

    chars=0
    if lower: chars+=26 #a-z
    if upper: chars+=26 #A-Z
    if nums: chars+=10 #0-9
    if sym: chars+=33  # all symbles

    #math, total possible=chars to the power of length#
    combos = chars**len(pw)
    secs = combos//(speed*2)
    bits = len(pw)*math.log2(chars)

    if pw.lower() in common:
        secs=0
        bits=0

    #turn into readable text
    if secs<1:
        t='instantly'
    elif secs<60:
        t=str(secs)+' seconds'
    elif secs<3600:
        t=str(secs//60)+'minutes'
    elif secs<86400:
        t=str(secs//3600)+' hours'
    elif secs<31536000:
        t=str(secs//86400)+' days'
    else:
        years=secs//31536000
        if years<1000:
            t=str(years)+' years'
        else:
            tril=0
            while years>=1000000000000:
                years=years/1000000000000
                tril+=1
            if years>=1000000000:
                t=str(years/1000000000)+' billion'
            elif years>=1000000:
                t=str(years//1000000)+' million'
            elif years>=1000:
                t=str(years//1000)+ ' thousand'
            else:
                t=str(years)
            t=t+' trillion'*tril+' years'
    if t.startswith('1 ') and t.endswith('s') and 'trillion' not in t and 'thousand' not in t and 'millions' not in t and 'billions' not in t:
        t=t[:-1]
    time_lbl.config(text=t)

    if pw.lower() in common:
        col='#d9312b';word='very weak'
        msg="thats a common password"
    
    elif bits<28:
        col='#d9312b';word='very weak'
        msg='cracked before u blink'
    elif bits<40:
        col='#f0862f'; word='weak'
        msg='if someone really wants it hell get it quickly'
    elif bits<60:
        col='#e6c288';word='medium'
        msg='u can make it longer'
    elif bits<80:
        col='#7cc142'; word='strong'
        msg='nice password'
    else:
        col='#2db11b'; word='very strong'
        msg='this is a greate password'
    box.config(bg=col)
    rating.config(text=word,bg=col)
    review.config(text='revirew: ' + msg)

    if '67' in pw: #this is last so it will overide everythinggggggg
        title.config(text=' 676766767676766767676766767676676767667676676766767')
        time_lbl.config(text='6? 7?')
        review.config(text='review six sevennnnnnnn')
        party('67')
    elif 'sigma' in pw.lower(): 
        title.config(text='SIGMASIGMASIGMA HAHAAHAHAHAAHAHAHAHAHAHHAH')
        box.config(bg='black'); rating.config(text='sigma', bg='black')
        time_lbl.config(text='never. sigmas cannit be... cracked :)')
        review.config(text='review: WhaT THe SIgMa')
        party('sigma')

txt.trace_add('write',update) #call update every tume text changes




window.mainloop()