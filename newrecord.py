from tkinter import *
import mysql.connector
from tkinter.messagebox import *
import os
top=Tk()
top.title("School Management System->new-record")
top.geometry('900x500')
top['bg']='yellow'


mydb=mysql.connector.connect(host='localhost',user='root',password='',database='sms')
mycursor=mydb.cursor()

nameLabel = Label(top, text="Enter your name", width=40, anchor='w',
                     font=("Sylfaen", 15)).grid(row=1, column=0, padx=(10,0),
                                                pady=(100, 0))
collegeLabel = Label(top, text="Enter your college", width=40, anchor='w',
                        font=("Sylfaen", 15)).grid(row=2, column=0, padx=(10,0))
phoneLabel = Label(top, text="Enter your phone number", width=40, anchor='w',
                      font=("Sylfaen", 15)).grid(row=3, column=0, padx=(10,0))
addressLabel = Label(top, text="Enter your address", width=40, anchor='w',
                        font=("Sylfaen", 15)).grid(row=4, column=0, padx=(10,0))

nameEntry = Entry(top, width = 30,font=("Sylfaen", 15))
collegeEntry = Entry(top, width = 30,font=("Sylfaen", 15))
phoneEntry = Entry(top, width = 30,font=("Sylfaen", 15))
addressEntry = Entry(top, width = 30,font=("Sylfaen", 15))

nameEntry.grid(row=1, column=1, padx=(0,0), pady=(100, 20))
collegeEntry.grid(row=2, column=1, padx=(0,0), pady = 20)
phoneEntry.grid(row=3, column=1, padx=(0,0), pady = 20)
addressEntry.grid(row=4, column=1, padx=(0,0), pady = 20)

def SaveData():
    mydb = mysql.connector.connect(host='localhost', user='root', password='', database='sms')
    mycursor = mydb.cursor()
    name=nameEntry.get()
    collage=collegeEntry.get()
    phone=phoneEntry.get()
    adder=addressEntry.get()
    sql="insert into student (name,collage,phone,address)values(%s,%s,%s,%s)"
    val=(name,collage,phone,adder)

    mycursor.execute(sql,val)
    mydb.commit()
    showinfo('Database','Recond Save Successfully')
    mydb.close()




btnSave=Button(top,text='Save',width=25,font=("Sylfaen", 15),command=SaveData)
btnSave.grid(row=5,column=1)

top.mainloop()