from tkinter import *
import os
from tkinter import messagebox

top=Tk()
top.title("School Management System")
top.geometry('600x300')
top['bg']='yellow'
canvas=Canvas(top)
canvas.pack()
myimage=PhotoImage(file='img1.png')
canvas.create_image(10,10,anchor=NW,image=myimage)

logninTxt=Label(top,text='Login Form',fg='red', font=("Sylfaen", 30));
logninTxt.place(x=50,y=30)

usernamelbl=Label(top,text='User Name',fg='black',font=("Sylfaen",15))
usernamelbl.place(x=50,y=100)

usernametxt=Entry(top,font=("Sylfaen",15))
usernametxt.place(x=200,y=100)

passwordlbl=Label(top,text='Password',fg='black',font=("Sylfaen",15))
passwordlbl.place(x=50,y=150)

passwordxt=Entry(top,font=("Sylfaen",15),show='*')
passwordxt.place(x=200,y=150)

def Login():
    uname=usernametxt.get()
    pas=passwordxt.get()
    if(uname=="Admin" and pas=="Admin"):
        os.system('homepage.py')
    else:
        messagebox.showwarning("Warning","Wrong user name or password")



loginbutton=Button(top,text="Login",font=("Sylfaen",15),command=Login)
loginbutton.place(x=200,y=200)

cancelbutton=Button(top,text="Clear",font=("Sylfaen",15))
cancelbutton.place(x=350,y=200)


top.mainloop()