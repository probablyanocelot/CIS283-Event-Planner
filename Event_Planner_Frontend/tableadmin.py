import os
import sys
import re
import tkinter
import sqlite3
from tkinter import INSERT, messagebox

# Create root and frame
root = tkinter.Tk()
root.title("Table Management form")
root.geometry('425x350')
frame = tkinter.Frame(root, bg = 'lightgray')
frame.pack(fill=tkinter.BOTH, expand=True)

def table():

    # Acccount method:  Validates new table request

    # connect to seating.db
    conn=sqlite3.connect('seating.db')
    database_file = "seating.db"
    # if the file exists, show a message
    if os.path.isfile(database_file):
        print(f"The SQLite database '{database_file}' exists.")
    # if the file does not exist, create it and commit a table record
    else:
        print(f"The SQLite database '{database_file}' does not exist.")
        conn.execute('CREATE TABLE IF NOT EXISTS seating(tablenumber INTEGER, tablepriority TEXT, tableseats TEXT, eventname TEXT)')
        conn.execute("INSERT INTO seating(tablenumber, tablepriority, tableseats, eventname) VALUES('1','1','8', 'March 2026 AUSA Dinner')")
    # commit
    conn.commit()
    # create a cursor
    cursor=conn.cursor()
    # see if table_number and table_priority are in the db
    cursor.execute("SELECT * FROM seating where tablenum=? AND event = ?", ( table_number.get(), event_name.get()))
    # fetch a row
    row=cursor.fetchone()
    # if the row exist for this tble/event you already have an table
    # this is where you will call another py to run
    # else create an table
    if row and len(sys.argv) < 1:
        # If this tablenumber and eventname already exist in seating.db, then you can't create another table
        messagebox.showinfo(title="table Exists", message="This table/event already exists!")
        conn.close()
    else:
        # create a new table in seating.db.  
        create_user(table_number, table_priority, table_seats, event_name)
        conn.close()
        sys.exit() 

def create_user (tblnum, tblpri, tblseats, eventnm):

    # Method to enter a new user requesting an table

    # connect to seating.db
    conn=sqlite3.connect('seating.db')
    database_file = "seating.db"
    # commit
    conn.commit()
    # create a cursor
    cursor=conn.cursor()

    # SQL insert and update query strings
    sql_insert_query = "INSERT INTO seating(tablenum, priority, seats, event) VALUES (?, ?, ?, ?)"
    sql_update_query = "UPDATE seating SET priority = ?, seats = ?, event = ? WHERE tablenum = ?"

    # Cursor Execute for updated or new user record
    if len(sys.argv) > 1:
        cursor.execute(sql_update_query, (tblpri.get(), tblseats.get(), eventnm.get(), tblnum.get()))
        messagebox.showinfo(title="table Update", message="table has been updated.")
    else:
        cursor.execute(sql_insert_query, (tblnum.get(), tblpri.get(), tblseats.get(), eventnm.get()))
        messagebox.showinfo(title="table Creation", message="table has been created.")

    conn.commit()
    conn.close()
    sys.exit() 

# Create variables
table_number=tkinter.IntVar()
table_priority=tkinter.IntVar()
table_seats=tkinter.IntVar()
event_name=tkinter.StringVar()
    
if len(sys.argv) > 1:
    function_name = "Edit a Table"
else:
    function_name = "Add a Table"

# Creating Widgets for labels, entry fields, and buttons
# Place widgets on the screen using columns and rows
# 4 columns are needed for this UI

# Row 00 - Create an Table Management Window label
management_label = tkinter.Label(frame, text=function_name, font=("arial", 20, "bold"), bg = 'lightgray', fg = "#000000")
management_label.grid(row=0, column=1, columnspan=4, sticky=tkinter.EW, pady=25)

# Row 01 - Table label and entry field
table_label = tkinter.Label(frame, text="Table Number", font=("arial", 14), bg = 'lightgray', fg = "#000000")
table_label.grid(row=1, column=0, sticky=tkinter.E, padx=5)
table_entry = tkinter.Entry(frame, textvariable=table_number, font=("arial", 14))
table_entry.grid(row=1, column=1, columnspan=4, sticky=tkinter.EW, pady=5)

# Row 02 - Priority label and entry field
priority_label = tkinter.Label(frame, text="Table Priority", font=("arial", 14), bg = 'lightgray', fg = "#000000")
priority_label.grid(row=2, column=0, sticky=tkinter.E, padx=5)
priority_entry = tkinter.Entry(frame, textvariable=table_priority, font=("arial", 14))
priority_entry.grid(row=2, column=1, columnspan=4, sticky=tkinter.EW, pady=5)

# Row 03 - Seats label and entry field
seats_label = tkinter.Label(frame, text="Seats per Table", font=("arial", 14), bg = 'lightgray', fg = "#000000")
seats_label.grid(row=3, column=0, sticky=tkinter.E, padx=5)
seats_entry = tkinter.Entry(frame, textvariable=table_seats, font=("arial", 14))
seats_entry.grid(row=3, column=1, columnspan=4, sticky=tkinter.EW, pady=5)

# Row 04 - Event label and entry field
event_label = tkinter.Label(frame, text="Event Name", font=("arial", 14), bg = 'lightgray', fg = "#000000")
event_label.grid(row=4, column=0, sticky=tkinter.E, padx=5)
event_entry = tkinter.Entry(frame, textvariable=event_name, font=("arial", 14))
event_entry.grid(row=4, column=1, columnspan=4, sticky=tkinter.EW, pady=5)

# Row 05: Request table commit button
request_button = tkinter.Button(frame, text=function_name, font=("arial", 14), command=table, bg = "#023508", fg = "#F5F0F0")
request_button.grid(row=5, column=1, columnspan=5, sticky=tkinter.EW, pady=20) 

# Pass all the values for the selected seating.db row into table admin
if len(sys.argv) > 1:
        #print(f"Parameter 0: {sys.argv[0]}")
        #print(f"Parameter 1: {sys.argv[1]}")
        #print(f"Parameter 2: {sys.argv[2]}")
        #print(f"Parameter 3: {sys.argv[3]}")
        #print(f"Parameter 4: {sys.argv[4]}")

        table_number.set(sys.argv[1])
        table_priority.set(sys.argv[2])
        table_seats.set(sys.argv[3])
        event_name.set(sys.argv[4])

frame.pack()

root.mainloop()