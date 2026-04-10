import os
import sys
import re
import tkinter
import sqlite3
from tkinter import INSERT, messagebox

window = tkinter.Tk()
window.title("Administrator Switch")
window.geometry('540x380')
window.configure(bg = 'lightgray')

def accounts():

    # Select the userview.py script
    script_name = "userview.py"

    # Build the command to pass the username and status to users
    command = f"python {script_name} {user_name} {user_status}"

    # Run users
    os.system(command)

    # Shut down login after return from users 
    sys.exit() 

def assets():

    # Go to the assets.py script
    script_name = "assets.py"
    messagebox.showinfo(title="Successfull Log in", message="JACOB - here is where you will want to put the UI for the backend that lets the ADMIN edit things like table assignement.  Right now it goes to the UI from a previous project I worked on.")

    # Build the command to pass the username and status to users
    command = f"python {script_name} {user_name} {user_status}"

    # Run users
    os.system(command)

    # Shut down login after return from users 
    sys.exit() 

def spreadsheets():

    # Go to the spreadsheets.py script
    # script_name = "spreadseets.py"
    messagebox.showinfo(title="Successfull Log in", message="JACOB - here is where we will want to put the Python script for exporting spreadsheets based on the backend data. This is not done yet.")

    # Build the command to pass the username and status to users
    # command = f"python {script_name} {user_name} {user_status}"

    # Run users
    # os.system(command)

    # Shut down login after return from users 
    # sys.exit() 


def tables():

    # Go to the tableview.py script
    script_name = "tableview.py"

    # Build the command to pass the username and status to users
    command = f"python {script_name} {user_name} {user_status}"

    # Run users
    os.system(command)

    # Shut down login after return from users 
    sys.exit() 

# Create the frame
frame = tkinter.Frame(bg = 'lightgray')

# Creating Widgets for labels, entry fields, and buttons
# Place widgets on the screen using columns and rows

# Row 00 - Switch Screen Window label
switch_label = tkinter.Label(frame, text="Administrator Switch Screen", font=("arial", 25, "bold"), bg = 'lightgray', fg = "#000000")
switch_label.grid(row=0, column=0, columnspan=2, sticky="news", pady=20)

# Row 01 - User Account Management button switches to userview.py
user_button = tkinter.Button(frame, text="User Account Management", font=("arial", 14), command=accounts, bg = "#2B07F8", fg = "#FFFFFF")
user_button.grid(row=1, column=0, columnspan=2, pady=5, padx=5, sticky="ew")

# Row 02 - Attendee Management button switches to accountadmin.py
attendee_button = tkinter.Button(frame, text="Attendee Management", font=("arial", 14), command=assets, bg = "#2B07F8", fg = "#FFFFFF")
attendee_button.grid(row=2, column=0, columnspan=2, pady=5, padx=5, sticky="ew")

# Row 03 - Excel Report Export button switches to excelreport.py (TBDL)
report_button = tkinter.Button(frame, text="Excel Report Export", font=("arial", 14), command=spreadsheets, bg = "#2B07F8", fg = "#FFFFFF")
report_button.grid(row=3, column=0, columnspan=2, pady=5, padx=5, sticky="ew")

# Row 04 - Table Ranking Management button switches to tablerank.py (TBDL)
table_button = tkinter.Button(frame, text="Table Ranking Management", font=("arial", 14), command=tables, bg = "#2B07F8", fg = "#FFFFFF")
table_button.grid(row=4, column=0, columnspan=2, pady=5, padx=5, sticky="ew")

# Row 05 - Logout button exits login and terminates the program
logout_button = tkinter.Button(frame, text="Logout", font=("arial", 14), command=assets, bg = "#095C02", fg = "#FFFFFF")
logout_button.grid(row=5, column=0, columnspan=2, pady=15, padx=5, sticky="ew")

# If passed from LOGIN, save username and status to pass to either assets or users
if len(sys.argv) > 1:
        print(f"this is in SWITCH")          # Comment out after development
        print(f"Parameter 0: {sys.argv[0]}") # Comment out after development
        print(f"Parameter 1: {sys.argv[1]}") # Comment out after development
        print(f"Parameter 2: {sys.argv[2]}") # Comment out after development
        user_name = sys.argv[1]
        user_status = sys.argv[2]
        
frame.pack()

window.mainloop()