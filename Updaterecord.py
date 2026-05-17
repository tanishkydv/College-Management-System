from tkinter import *
import mysql.connector
from tkinter.messagebox import *
import os
top=Tk()
top.title("School Management System->Update-record")
top.geometry('900x500')
top['bg']='yellow'

mydb=mysql.connector.connect(host='localhost',user='root',password='',database='sms')
mycursor=mydb.cursor()
idLabel = Label(top, text="Enter your id", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=1, column=0, padx=(10,0),
                                                pady=(40, 0))
idEntry = Entry(top, width = 30,font=("Sylfaen", 15))
nameEntry = Entry(top, width = 30,font=("Sylfaen", 15),state=DISABLED)
collageEntry = Entry(top, width = 30,font=("Sylfaen", 15),state=DISABLED)
phoneEntry = Entry(top, width = 30,font=("Sylfaen", 15),state=DISABLED)
addressEntry = Entry(top, width = 30,font=("Sylfaen", 15),state=DISABLED)
def SearchData():

    nameEntry['state'] = NORMAL
    collageEntry['state'] = NORMAL
    phoneEntry['state'] = NORMAL
    addressEntry['state'] = NORMAL
    sql=("Select * from student where id=%s")
    id=(int(idEntry.get()),)
    mycursor.execute(sql,id)

    result=mycursor.fetchall()

    if len(result)==0:
        showwarning("Not Found","Sorry Record Not Found")
    else:
        for row in result:
            nameEntry.insert(0,row[1])
            collageEntry.insert(0,row[2])
            phoneEntry.insert(0,row[3])
            addressEntry.insert(0,row[4])




sbutton=Button(top,text='Search',width=10,font=("Sylfaen", 10),command=SearchData).grid(row=1,column=2,padx=(5,0),pady=(40,0))
nameLabel = Label(top, text="Enter your name", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=2, column=0, padx=(10,0),
                                                pady=(30, 0))
idEntry.grid(row=1, column=1,  pady= (40,0))
nameEntry.grid(row=2, column=1,  pady= (30,0))

collageLabel = Label(top, text="Enter your collage name", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=3, column=0, padx=(10,0),
                                                pady=(30, 0))
collageEntry.grid(row=3, column=1,  pady= (30,0))

phoneLabel = Label(top, text="Enter your Phone no", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=4, column=0, padx=(10,0),
                                                pady=(30, 0))
phoneEntry.grid(row=4, column=1,  pady= (30,0))

addresLabel = Label(top, text="Enter your Address", width=30, anchor='w',
                     font=("Sylfaen", 15)).grid(row=5, column=0, padx=(10,0),
                                                pady=(30, 0))
addressEntry.grid(row=5, column=1,  pady= (30,0))

def UpdateData():
    sql = ("update student set name=%s,collage=%s,phone=%s,address=%s where id=%s")
    value = (nameEntry.get(),collageEntry.get(),phoneEntry.get(),addressEntry.get(),int(idEntry.get()))
    mycursor.execute(sql, value)
    mydb.commit()
    showinfo('Update Record',"Record Update Successfully")
    top.destroy()

    os.system('Showrecord.py')

updateButton=Button(top,width=30, text='Update',font=("Sylfaen", 15),command=UpdateData).grid(row=6, column=1,  pady= (30,0))

top.mainloop()