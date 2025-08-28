import tkinter as tk
from PIL import Image, ImageTk
import random
import sys
import os
import keyboard

# === Sprite filenames ===
frame_filenames = ["SunflowerCenter.png", "SunflowerLeft.png", "SunflowerCenter.png", "SunflowerRight.png"]

# === Global Variables ===
photo = None
cached_images = []
current_frame = 0

# Window size and screen position
window_width = 400
window_height = 400

# Support PyInstaller temp path
def resource_path(relative_path):
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# === Preload images ===
def preload_images():
    global cached_images
    for filename in frame_filenames:
        try:
            img = Image.open(resource_path(filename))
            img = img.resize((400, 400), Image.LANCZOS)  # Resize for consistency
            cached_images.append(img)
        except Exception as e:
            print(f"Error loading image {filename}: {e}")

# === Frame update ===
def update_frame():
    global current_frame, photo
    try:
        img = cached_images[current_frame]
        photo = ImageTk.PhotoImage(img)
        pet_canvas.itemconfig(pet, image=photo)
        current_frame = (current_frame + 1) % len(frame_filenames)
    except Exception as e:
        print(f"Error updating frame: {e}")

    # Schedule next frame
    root.after(300, update_frame)

# === Main window setup ===
root = tk.Tk()
root.title("Desktop Pet")

# Position bottom-left
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_position = screen_width - window_width
y_position = screen_height - window_height
root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

# Transparent + always-on-top + no borders
root.attributes("-transparentcolor", "white")
root.attributes("-topmost", True)
root.overrideredirect(True)

# Create canvas
pet_canvas = tk.Canvas(root, width=window_width, height=window_height, bg="white", bd=0, highlightthickness=0)
pet_canvas.pack()

# Starting position
image_width, image_height = 400, 400
current_x = window_width - image_width // 2
current_y = window_height - image_height // 2

# Creating pet
pet = pet_canvas.create_image(current_x, current_y, image=photo)
# Bind left-click to the pet image
#pet_canvas.tag_bind(pet, "<Button-1>", on_pet_click)

# Load images and place pet
preload_images()

try:
    img = cached_images[current_frame]
    photo = ImageTk.PhotoImage(img)
    pet = pet_canvas.create_image(current_x, current_y, image=photo)
except Exception as e:
    print(f"Error creating initial pet: {e}")

# Function: End Program
def end_program():
    print("Elio's gone home :)")
    root.destroy()
# Adding hotkey to end program: CTRL + SHIFT + J
keyboard.add_hotkey('ctrl+shift+j', end_program)

# MAIN PROGRAM
# Start loops
update_frame()

# Run
root.mainloop()