from tkinter import *
import os
import mysql.connector
from tkinter.messagebox import *
top=Tk()
top.title("School Management System->delete-record")
top.geometry('800x400')
top['bg']='yellow'

mydb=mysql.connector.connect(host='localhost',user='root',password='',database='sms')
mycursor=mydb.cursor()
idLabel = Label(top, text="Enter your id", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=1, column=0, padx=(10,0),
                                                pady=(40, 0))
idEntry = Entry(top, width = 30,font=("Sylfaen", 15))
def DeleteData():
    id=idEntry.get()
    sql="delete from student where id='"+id+"'"

    mycursor.execute(sql)
    mydb.commit()
    showinfo("Delete Reocrd","Record Delete Succefully")

idEntry.grid(row=1, column=1,  pady= (40,0))
DeleteButton=Button(top,width=30, text='Delete Record',font=("Sylfaen", 15),command=DeleteData).grid(row=6, column=1,  pady= (30,0))

top.mainloop()