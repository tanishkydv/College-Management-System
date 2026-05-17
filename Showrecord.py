from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import os
top=Tk()
top.title("Collage Management System->delete-record")
top.geometry('800x400')
top['bg']='yellow'

mydb=mysql.connector.connect(host='localhost',user='root',password='',database='sms')
mycursor=mydb.cursor()
top.title("Display results")
appLabel = Label(top, text="Collage  Management System",
                        fg="#06a099", width=40)
appLabel.config(font=("Sylfaen", 30))
appLabel.pack()

tree = ttk.Treeview(top)
tree["columns"] = ("one", "two", "three", "four")

tree.heading("one", text="Student Name")
tree.heading("two", text="College Name")
tree.heading("three", text="Phone Number ")
tree.heading("four", text="Address")

mycursor.execute("SELECT * FROM student")
cur=mycursor.fetchall()
i = 0

for row in cur:
    tree.insert('', i, text="Student " + str(row[0]),
                values=(row[1], row[2],
                        row[3], row[4]))
    i = i + 1

tree.pack()

top.mainloop()