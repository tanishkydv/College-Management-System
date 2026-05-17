from tkinter import *
import mysql.connector
from tkinter.messagebox import *
import os
top=Tk()
top.title("School Management System->Home")
top.geometry('800x400')
top['bg']='yellow'
canvas=Canvas(top)
canvas.pack()
myimage=PhotoImage(file='img_1.png')
canvas.create_image(10,10,anchor=NW,image=myimage)
mydb=mysql.connector.connect(host='localhost',user='root',password='',database='sms')
mycursor=mydb.cursor()
menubar = Menu(top)
lbltext=Label(top,text='School Management System',font=('Sylfaen',30),fg='#06a099')
lbltext.place(x=150,y=10)

lbltext=Label(top,text='Student Name',font=('Sylfaen',15),fg='black')
lbltext.place(x=150,y=90)
lblName=Label(top,text='Tanishk yadav',font=('Sylfaen',15),fg='black')
lblName.place(x=400,y=90)

lbl2=Label(top,text='Enrollment No',font=('Sylfaen',15),fg='black')
lbl2.place(x=150,y=120)
lbl2=Label(top,text='E21444738900006',font=('Sylfaen',15),fg='black')
lbl2.place(x=400,y=120)

lbl3=Label(top,text='Year',font=('Sylfaen',15),fg='black')
lbl3.place(x=150,y=150)
lbl3=Label(top,text='2022-23',font=('Sylfaen',15),fg='black')
lbl3.place(x=400,y=150)

lbl4=Label(top,text='Branch',font=('Sylfaen',15),fg='black')
lbl4.place(x=150,y=180)
lbl4=Label(top,text='Computer Science',font=('Sylfaen',15),fg='black')
lbl4.place(x=400,y=180)




file = Menu(menubar, tearoff=0)

def newrecord():
    os.system('newrecord.py')

file.add_command(label="New Record",underline=0,command=newrecord)
def updaterecord():
    os.system('Updaterecord.py')

file.add_command(label="Update Record" ,underline=0,command=updaterecord)

def deleterecord():
    os.system('Deleterecord.py')

file.add_command(label="Delete Record",underline=0,command=deleterecord)

def showrecord():
    os.system('Showrecord.py')
file.add_command(label="Show All Record",underline=5,command=showrecord)

def searchrecord():
    os.system('Searchrecord.py')
file.add_command(label="Search Record",underline=0,command=searchrecord)
def close():
    top.destroy()
file.add_command(label="Close",underline=0,command=close)
menubar.add_cascade(label="File", underline=0, menu=file)
top.config(menu=menubar)
top.mainloop()