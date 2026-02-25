import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3", ".wav"],
    "Programs": [".exe", ".msi"],
    "Archives": [".zip", ".rar"]
}

selected_folder = ""

# Select folder function
def select_folder():
    global selected_folder
    selected_folder = filedialog.askdirectory()
    folder_label.config(text="Selected Folder: " + selected_folder)

# Organize function
def organize_files():
    if not selected_folder:
        messagebox.showwarning("Warning", "Please select a folder first")
        return

    for folder in file_types:
        folder_path = os.path.join(selected_folder, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

    for file in os.listdir(selected_folder):
        file_path = os.path.join(selected_folder, file)

        if os.path.isfile(file_path):
            for folder, extensions in file_types.items():
                if file.lower().endswith(tuple(extensions)):
                    shutil.move(file_path, os.path.join(selected_folder, folder, file))

    messagebox.showinfo("Success", "Files organized successfully!")

# GUI window
window = tk.Tk()
window.title("File Organizer")
window.geometry("1920x1080")

title = tk.Label(window, text="File Organizer Tool", font=("Times New Roman", 16))
title.pack(pady=10)

folder_label = tk.Label(window, text="Selected Folder: None")
folder_label.pack(pady=5)

select_button = tk.Button(window, text="Select Folder", command=select_folder)
select_button.pack(pady=5)

organize_button = tk.Button(window, text="Organize Files", command=organize_files)
organize_button.pack(pady=5)

window.mainloop()