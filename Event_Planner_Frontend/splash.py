import tkinter as tk
import os
import sys
import sqlite3
from tkinter import INSERT, messagebox

from PIL import Image, ImageTk  # Requires: pip install pillow

def login_app():
    # Method for resetting your password
    os.system("login.py")
    

def show_splash():
    splash = tk.Tk()
    splash.overrideredirect(True)  # Hide title bar

    # Center the splash screen
    width, height = 525, 700
    screen_width = splash.winfo_screenwidth()
    screen_height = splash.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    splash.geometry(f"{width}x{height}+{x}+{y}")

    # Load and display logo
    try:
        # Use Pillow to handle various image formats
        img = Image.open("AUSA_logo.png")
        photo = ImageTk.PhotoImage(img)
        label = tk.Label(splash, image=photo, bg="white")
        label.image = photo  # Keep a reference to avoid garbage collection
        label.pack(expand=True, fill="both")
    except Exception as e:
        tk.Label(splash, text="Loading...", font=("Arial", 20)).pack(expand=True)

    # Transition to main app after 3 seconds
    splash.after(3000, lambda: [splash.destroy(), login_app()])
    splash.mainloop()

if __name__ == "__main__":
    show_splash()