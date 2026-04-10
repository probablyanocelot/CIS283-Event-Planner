import sqlite3
import os
import sys
import re
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


class MainWindowUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Assets")
        self.root.geometry("1400x650")
        
        # Real user data - modified to use username and status passed from LOGIN - Nick
        self.current_user = user_name # Nick
        if user_status == "ADMIN": # Nick
            self.is_admin = True # Nick
            print(f"is_admin is TRUE: {self.is_admin}") # Nick
        else: # Nick
            self.is_admin = False  # Nick
            print(f"is_admin is FALSE: {self.is_admin}") # Nick
        
        self.create_widgets()
        self.load_sample_data()
        
    def create_widgets(self):
        """Create the main Assets window UI"""
        
        # Top frame for user info and logout
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill='x', padx=10, pady=5)
        
        role = "Administrator" if self.is_admin else "User"
        tk.Label(top_frame, text=f"Logged in as: {self.current_user} ({role})", 
                font=('Arial', 10)).pack(side='left')
        
        tk.Button(top_frame, text="Logout", command=self.logout, width=10).pack(side='right')
        
        # Admin menu access
        if self.is_admin:
            tk.Button(top_frame, text="Manage Users", command=self.manage_users, 
                     width=12).pack(side='right', padx=5)
        
        # Button bar
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        self.search_btn = tk.Button(btn_frame, text="Search", width=12, command=self.search_assets)
        self.search_btn.pack(side='left', padx=2)
        
        self.checkout_btn = tk.Button(btn_frame, text="Check-out", width=12, command=self.checkout_asset)
        self.checkout_btn.pack(side='left', padx=2)
        
        self.checkin_btn = tk.Button(btn_frame, text="Check-in", width=12, command=self.checkin_asset)
        self.checkin_btn.pack(side='left', padx=2)
        
        self.edit_btn = tk.Button(btn_frame, text="Edit", width=12, command=self.edit_asset)
        self.edit_btn.pack(side='left', padx=2)
        
        self.add_btn = tk.Button(btn_frame, text="Add", width=12, command=self.add_asset)
        self.add_btn.pack(side='left', padx=2)
        
        self.delete_btn = tk.Button(btn_frame, text="Delete", width=12, command=self.delete_asset)
        self.delete_btn.pack(side='left', padx=2)
        
        # Admin-only buttons grayed out for regular users
        if not self.is_admin:
            self.edit_btn.config(state='disabled', bg='lightgray')
            self.add_btn.config(state='disabled', bg='lightgray')
            self.delete_btn.config(state='disabled', bg='lightgray')
            
            note_label = tk.Label(self.root, text="Greyed out buttons are only available to the Administrator", 
                                 font=('Arial', 9, 'italic'), fg='gray')
            note_label.pack()
        
        # Frame for table
        table_frame = tk.Frame(self.root)
        table_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Treeview for assets
        columns = ('Asset ID', 'Asset Name', 'Manufacturer', 'Serial Number', 'Purchase Date', 
                  'Initial Cost', 'Depreciation', 'Location', 'Condition', 'Maintenance', 'Check Out Status')
        
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=20)
        
        for col in columns:
            self.tree.heading(col, text=col)
            if col == 'Asset ID':
                self.tree.column(col, width=80)
            elif col in ['Initial Cost', 'Depreciation']:
                self.tree.column(col, width=100)
            elif col == 'Maintenance':
                self.tree.column(col, width=90)
            else:
                self.tree.column(col, width=120)
        
        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
    
    def load_sample_data(self):
        """Load sample asset data for demo"""
        sample_assets = [
            ('ASSET-0001', 'Scalpel Handle #3', 'Medline', 'SN123456789', '2023-01-15', 
             '25.00', '15.00', 'Nursing Skills Lab', 'Good', 'No', 'Available'),
            ('ASSET-0002', 'Disposable Syringe 10ml', 'BD', 'SN987654321', '2022-06-20', 
             '2.00', '1.00', 'Classroom Supply Cabinet', 'Fair', 'Yes', 'Available'),
            ('ASSET-0003', 'Suture Kit – Absorbable', 'Ethicon', 'SN555666777', '2023-09-10', 
             '45.00', '35.00', 'Simulation Lab', 'Excellent', 'No', 'Checked Out'),
            ('ASSET-0004', 'Surgical Forceps', 'Sklar', 'SN111222333', '2021-03-05', 
             '60.00', '30.00', 'Sterile Practice Station', 'Good', 'No', 'Available'),
            ('ASSET-0005', 'IV Start Kit', 'Cardinal Health', 'SN444555666', '2024-01-20', 
             '75.00', '65.00', 'Skills Practice Cart', 'Excellent', 'No', 'Available'),
            ('ASSET-0006', 'Needle Holder', 'Aesculap', 'SN777888999', '2022-11-12', 
             '40.00', '20.00', 'Lab Storage Room', 'Poor', 'Yes', 'Available'),
            ('ASSET-0007', 'Surgical Scissors', 'Miltex', 'SN000111222', '2020-08-15', 
             '55.00', '25.00', 'Nursing Classroom 102', 'Good', 'No', 'Checked Out'),
            ('ASSET-0008', 'Disposable Scalpel Blades', 'Feather', 'SN333444555', '2023-05-08', 
             '15.00', '10.00', 'Supply Prep Area', 'Excellent', 'No', 'Available'),
        ]
        
        for asset in sample_assets:
            self.tree.insert('', 'end', values=asset)
    
    def on_select(self, event):
        """Handle item selection"""
        selected = self.tree.selection()
        if selected:
            print(f"Selected: {self.tree.item(selected[0])['values'][0]}")
    
    def search_assets(self):
        """Open search dialog"""
        search_window = tk.Toplevel(self.root)
        search_window.title("Search Assets")
        search_window.geometry("400x250")
        search_window.transient(self.root)
        search_window.grab_set()
        
        tk.Label(search_window, text="Search by:", font=('Arial', 10, 'bold')).pack(pady=10)
        
        frame = tk.Frame(search_window)
        frame.pack(pady=10)
        
        tk.Label(frame, text="Field:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        search_field = ttk.Combobox(frame, width=20, state='readonly')
        search_field['values'] = ('Asset ID', 'Asset Name', 'Manufacturer', 'Serial Number', 'Location')
        search_field.current(0)
        search_field.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(frame, text="Search Term:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        search_term = tk.Entry(frame, width=22)
        search_term.grid(row=1, column=1, padx=5, pady=5)
        
        def perform_search():
            field = search_field.get()
            term = search_term.get().lower()
            
            if not term:
                messagebox.showwarning("Warning", "Please enter a search term")
                return
            
            # Clear previous selection
            for item in self.tree.get_children():
                self.tree.selection_remove(item)
            
            # Search and select matching items
            col_index = {'Asset ID': 0, 'Asset Name': 1, 'Manufacturer': 2, 
                        'Serial Number': 3, 'Location': 7}
            
            found = False
            for item in self.tree.get_children():
                values = self.tree.item(item)['values']
                if term in str(values[col_index[field]]).lower():
                    self.tree.selection_add(item)
                    self.tree.see(item)
                    found = True
            
            if found:
                messagebox.showinfo("Search", f"Found matching assets for '{term}'")
                search_window.destroy()
            else:
                messagebox.showinfo("Search", f"No assets found matching '{term}'")
        
        btn_frame = tk.Frame(search_window)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Search", command=perform_search, width=10).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=search_window.destroy, width=10).pack(side='left', padx=5)
    
    def checkout_asset(self):
        """Check out selected asset"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an asset to check out")
            return
        
        item = selected[0]
        values = list(self.tree.item(item)['values'])
        
        if values[10] == 'Checked Out':
            messagebox.showwarning("Warning", "This asset is already checked out")
            return
        
        # Create checkout dialog
        checkout_window = tk.Toplevel(self.root)
        checkout_window.title("Check Out Asset")
        checkout_window.geometry("400x250")
        checkout_window.transient(self.root)
        checkout_window.grab_set()
        
        tk.Label(checkout_window, text=f"Check Out: {values[0]}", 
                font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Label(checkout_window, text=f"{values[1]}", 
                font=('Arial', 10)).pack()
        
        frame = tk.Frame(checkout_window)
        frame.pack(pady=20)
        
        tk.Label(frame, text="Checked out by:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        user_entry = tk.Entry(frame, width=25)
        user_entry.insert(0, self.current_user)
        user_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(frame, text="Purpose:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        purpose_entry = tk.Entry(frame, width=25)
        purpose_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(frame, text="Expected Return:").grid(row=2, column=0, padx=5, pady=5, sticky='e')
        return_entry = tk.Entry(frame, width=25)
        return_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        return_entry.grid(row=2, column=1, padx=5, pady=5)
        
        def confirm_checkout():
            if not purpose_entry.get():
                messagebox.showwarning("Warning", "Please enter a purpose")
                return
            
            if not user_entry.get():
                messagebox.showwarning("Warning", "Please enter a user")
                return
            
            if not return_entry.get():
                messagebox.showwarning("Warning", "Please enter a return entry")
                return
            
            values[10] = 'Checked Out'
            self.tree.item(item, values=values)
            messagebox.showinfo("Success", f"Asset {values[0]} checked out successfully")
            checkout_window.destroy()
        
        btn_frame = tk.Frame(checkout_window)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Check Out", command=confirm_checkout, width=12).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=checkout_window.destroy, width=12).pack(side='left', padx=5)
    
    def checkin_asset(self):
        """Check in selected asset"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an asset to check in")
            return
        
        item = selected[0]
        values = list(self.tree.item(item)['values'])
        
        if values[10] == 'Available':
            messagebox.showwarning("Warning", "This asset is not checked out")
            return
        
        # Create checkin dialog
        checkin_window = tk.Toplevel(self.root)
        checkin_window.title("Check In Asset")
        checkin_window.geometry("400x250")
        checkin_window.transient(self.root)
        checkin_window.grab_set()
        
        tk.Label(checkin_window, text=f"Check In: {values[0]}", 
                font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Label(checkin_window, text=f"{values[1]}", 
                font=('Arial', 10)).pack()
        
        frame = tk.Frame(checkin_window)
        frame.pack(pady=20)
        
        tk.Label(frame, text="Condition:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        condition_combo = ttk.Combobox(frame, width=22, state='readonly')
        condition_combo['values'] = ('Excellent', 'Good', 'Fair', 'Poor')
        condition_combo.set(values[8])
        condition_combo.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(frame, text="Notes:").grid(row=1, column=0, padx=5, pady=5, sticky='ne')
        notes_text = tk.Text(frame, width=22, height=3)
        notes_text.grid(row=1, column=1, padx=5, pady=5)
        
        def confirm_checkin():
            values[8] = condition_combo.get()
            values[10] = 'Available'
            self.tree.item(item, values=values)
            messagebox.showinfo("Success", f"Asset {values[0]} checked in successfully")
            checkin_window.destroy()
        
        btn_frame = tk.Frame(checkin_window)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Check In", command=confirm_checkin, width=12).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=checkin_window.destroy, width=12).pack(side='left', padx=5)
    
    def edit_asset(self):
        """Edit selected asset"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an asset to edit")
            return
        
        item = selected[0]
        values = list(self.tree.item(item)['values'])
        
        # Create edit dialog
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Asset")
        edit_window.geometry("500x550")
        edit_window.transient(self.root)
        edit_window.grab_set()
        
        tk.Label(edit_window, text="Edit Asset", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Create form
        frame = tk.Frame(edit_window)
        frame.pack(pady=10, padx=20)
        
        fields = {}
        labels = ['Asset ID', 'Asset Name', 'Manufacturer', 'Serial Number', 'Purchase Date',
                 'Initial Cost', 'Depreciation', 'Location', 'Condition', 'Maintenance']
        
        for i, label in enumerate(labels):
            tk.Label(frame, text=f"{label}:", anchor='e').grid(row=i, column=0, padx=5, pady=5, sticky='e')
            
            if label == 'Condition':
                fields[label] = ttk.Combobox(frame, width=32, state='readonly')
                fields[label]['values'] = ('Excellent', 'Good', 'Fair', 'Poor')
                fields[label].set(values[i])
            elif label == 'Maintenance':
                fields[label] = ttk.Combobox(frame, width=32, state='readonly')
                fields[label]['values'] = ('Yes', 'No')
                fields[label].set(values[i])
            elif label == 'Asset ID':
                fields[label] = tk.Entry(frame, width=35, state='readonly')
                fields[label].insert(0, values[i])
            else:
                fields[label] = tk.Entry(frame, width=35)
                fields[label].insert(0, values[i])
            
            fields[label].grid(row=i, column=1, padx=5, pady=5)
        
        def save_changes():
            # Validate
            if not fields['Asset Name'].get():
                messagebox.showwarning("Warning", "Asset Name is required")
                return
            
            # Update values
            new_values = [fields[label].get() if label != 'Asset ID' else values[0] 
                         for label in labels]
            new_values.append(values[10])  # Keep checkout status
            
            self.tree.item(item, values=new_values)
            messagebox.showinfo("Success", "Asset updated successfully")
            edit_window.destroy()
        
        btn_frame = tk.Frame(edit_window)
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="Save", command=save_changes, width=12).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=edit_window.destroy, width=12).pack(side='left', padx=5)
    
    def add_asset(self):
        """Add new asset"""
        # Create add dialog
        add_window = tk.Toplevel(self.root)
        add_window.title("Add New Asset")
        add_window.geometry("500x550")
        add_window.transient(self.root)
        add_window.grab_set()
        
        tk.Label(add_window, text="Add New Asset", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Generate new asset ID
        existing_ids = [self.tree.item(item)['values'][0] for item in self.tree.get_children()]
        max_num = max([int(id.split('-')[1]) for id in existing_ids if '-' in id], default=0)
        new_id = f"ASSET-{str(max_num + 1).zfill(4)}"
        
        # Create form
        frame = tk.Frame(add_window)
        frame.pack(pady=10, padx=20)
        
        fields = {}
        labels = ['Asset ID', 'Asset Name', 'Manufacturer', 'Serial Number', 'Purchase Date',
                 'Initial Cost', 'Depreciation', 'Location', 'Condition', 'Maintenance']
        
        for i, label in enumerate(labels):
            tk.Label(frame, text=f"{label}:", anchor='e').grid(row=i, column=0, padx=5, pady=5, sticky='e')
            
            if label == 'Condition':
                fields[label] = ttk.Combobox(frame, width=32, state='readonly')
                fields[label]['values'] = ('Excellent', 'Good', 'Fair', 'Poor')
                fields[label].current(0)
            elif label == 'Maintenance':
                fields[label] = ttk.Combobox(frame, width=32, state='readonly')
                fields[label]['values'] = ('Yes', 'No')
                fields[label].current(1)
            elif label == 'Asset ID':
                fields[label] = tk.Entry(frame, width=35, state='readonly')
                fields[label].insert(0, new_id)
            elif label == 'Purchase Date':
                fields[label] = tk.Entry(frame, width=35)
                fields[label].insert(0, datetime.now().strftime("%Y-%m-%d"))
            else:
                fields[label] = tk.Entry(frame, width=35)
            
            fields[label].grid(row=i, column=1, padx=5, pady=5)
        
        def save_asset():
            # Validate
            if not fields['Asset Name'].get():
                messagebox.showwarning("Warning", "Asset Name is required")
                return
            
            # Create new asset
            new_values = [fields[label].get() for label in labels]
            new_values.append('Available')  # Default checkout status
            
            self.tree.insert('', 'end', values=new_values)
            messagebox.showinfo("Success", f"Asset {new_id} added successfully")
            add_window.destroy()
        
        btn_frame = tk.Frame(add_window)
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="Add Asset", command=save_asset, width=12).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=add_window.destroy, width=12).pack(side='left', padx=5)
    
    def delete_asset(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an asset to delete")
            return
        if messagebox.askyesno("Confirm", "Delete selected asset?"):
            self.tree.delete(selected[0])
            messagebox.showinfo("Success", "Asset deleted")
    
    def manage_users(self):

        messagebox.showinfo("Users", "User management - opens users window")
        # Modified to call the userview UI - Nick
        # Select the userview.py script
        script_name = "userview.py" # Nick
        # Build the command to pass the username and status to users - Nick
        command = f"python {script_name} {user_name} {user_status}" # Nick
        print(f"Passed user name in manage_user is: {user_name}") # Nick
        print(f"Passed user STATUS in manage_user is: {user_status}") # Nick
        os.system(command) # Nick
    
    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.destroy()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


# Main entry point
if __name__ == "__main__":

        # Added this to read the passed current username and status (USER or ADMIN) from the login process - Nick
    if len(sys.argv) > 1: # Nick
        user_name = sys.argv[1] # Nick
        user_status = sys.argv[2] # Nick

    print(f"Passed user name transfered to assets is: {user_name}") # Nick
    print(f"Passed user STATUS transfered to assets is: {user_status}") # Nick

    app = MainWindowUI()
    app.run()