import sqlite3
import os
import sys
import re
import tkinter as tk
from tkinter import ttk, messagebox
root = tk.Tk()
root.title("SQLite User Data Viewer")
root.geometry("1600x350")

conn = sqlite3.connect('login.db')
cursor = conn.cursor()

# If passed from LOGIN, save username and status to pass to either assets or users
print(f"I am testing sys.argv")          # Comment out after development
if len(sys.argv) > 1:
        print(f"Parameter 0: {sys.argv[0]}") # Comment out after development
        print(f"Parameter 1: {sys.argv[1]}") # Comment out after development
        print(f"Parameter 2: {sys.argv[2]}") # Comment out after development
        user_name = sys.argv[1]
        user_status = sys.argv[2]

# Switch to Administrator Switch Screen UI
def access_assets():
    messagebox.showinfo(title="Administrator Switch Screen", message="You are switching to the Administrator Switch Screen UI.")
    script_name = "switch.py"
    command = f"python {script_name} {user_name} {user_status}"
    os.system(command)
    conn.close() 
    sys.exit()  

# Function to load data into the Treeview
def load_data():
    for item in tree.get_children():
        tree.delete(item)  # Clear existing data
    cursor.execute("SELECT * FROM login")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def edit_selected_user():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("No Selection", "Please select one or more rows to edit.")
        return
    
    # messagebox.showinfo("Edit", "Edit functionality - opens edit form")
    # Extract Usernames of selected rows
    for item in selected_item:
        username = tree.item(item, "values")[0]  # Get the username from the Treeview
        password = tree.item(item, "values")[1]  # Get the password from the Treeview 
        firstname = tree.item(item, "values")[2]  # Get the firstname from the Treeview
        mi = tree.item(item, "values")[3]  # Get the mi from the Treeview
        lastname = tree.item(item, "values")[4]  # Get the Lastname from the Treeview
        email = tree.item(item, "values")[5]  # Get the email from the Treeview
        status = tree.item(item, "values")[6]  # Get the status from the Treeview
        organization = tree.item(item, "values")[7]  # Get the organization from the Treeview

    # messagebox.showinfo("Info", f"Current selection, {username}, {password}, {firstname}, {mi}, {lastname}, {email}, {status}, {organization}")
    script_name = "accountadmin.py"
    command = f"python {script_name} {username} \"{password}\" {firstname} \"{mi}\" {lastname} \"{email}\" \"{status}\" {organization}"

    os.system(command)
    load_data()

def add_new_user():
    # messagebox.showinfo("Add", "Add functionality - opens add form")
    os.system("accountadmin.py")
    load_data()

# Function to delete selected rows
def delete_selected_rows():
    selected_items = tree.selection()
    if not selected_items:
        messagebox.showwarning("No Selection", "Please select one or more rows to delete.")
        return

    # Extract Usernames of selected rows
    uns_to_delete = []
    for item in selected_items:
        db_un = tree.item(item, "values")[0]  # Get the Username from the Treeview
        uns_to_delete.append(db_un)

    # Delete from the database
    try:
        # Use executemany for deleting multiple rows efficiently
        cursor.executemany("DELETE FROM login WHERE username = ?", [(username,) for username in uns_to_delete])
        conn.commit()
        messagebox.showinfo("Success", f"{len(uns_to_delete)} row(s) deleted successfully.")
        load_data()  # Refresh the Treeview
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Error deleting rows: {e}")



def logout():
    if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
        root.destroy()

# Top frame for user info and logout
top_frame = tk.Frame(root)
top_frame.pack(fill='x', padx=10, pady=5)
        
if user_status == "ADMIN":
    role = "Administrator"
else:
    role = "User"

tk.Label(top_frame, text=f"Logged in as: {user_name} ({role})", font=('Arial', 10)).pack(side='left')
tk.Button(top_frame, text="Logout", command=logout, width=10).pack(side='right')
        
# Admin menu access
if user_status == "ADMIN":
    tk.Button(top_frame, text="Switch Screen", command=access_assets, width=12).pack(side='right', padx=5)
      
# Button bar
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# Edit button
edit_btn = tk.Button(button_frame, text="Edit", width=12, command=edit_selected_user)
edit_btn.pack(side='left', padx=2, pady=0)

# Add button       
add_btn = tk.Button(button_frame, text="Add", width=12, command=add_new_user)
add_btn.pack(side='left', padx=2, pady=0)

# Delete button 
delete_btn = tk.Button(button_frame, text="Delete Rows", width=12, command=delete_selected_rows)
delete_btn.pack(side='left', padx=2, pady=0)

# Go to Switch UI
# switch_btn = tk.Button(button_frame, text="Switch Screen", width=12, command=access_assets)
# switch_btn.pack(side='right', padx=500, pady=0)

# Create a Treeview widget
tree = ttk.Treeview(root, columns=("Username", "Password", "First Name", "Middle Initial", "Last Name", "Email", "Status", "Organization"), show="headings")
tree.heading("Username", text="Username")
tree.heading("Password", text="Password")
tree.heading("First Name", text="First Name")
tree.heading("Middle Initial", text="Middle Initial")
tree.heading("Last Name", text="Last Name")
tree.heading("Email", text="Email")
tree.heading("Status", text="Status")
tree.heading("Organization", text="Organization")
tree.pack(pady=10)

# Initial data load
load_data()

root.mainloop()

# Close the database connection when the application exits
conn.close()