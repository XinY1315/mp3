import mp3
supa_jellyous = open("./supajellyous.mp3", encoding = "utf8")
heartpt6 = open("./heartpt6.mp3", encoding = "utf8")
tian_tian = open(".tian_tian.mp3", encoding = "utf8")
song1 = mp3.load(supa_jellyous)
song2 = mp3.load(heartpt6)
song3 = mp3.load(tian_tian)
print()

import pygame
from pygame import mixer

playlist = [
    {
        "name" : "Jellyous",
        "length" : 2:43,
        "album cover" : ""
    },
    {
        "name" : "Heart pt.6",
        "length" : 4:52,
        "album cover"
    
    }
]
def music():
    x = input("What song do you want to hear? Choose from 1-3")
    if x == "supa jellyous":
        pygame.mixer.music.load("supa_jellyous.mp3")
        pygame.mixer.music.play("supa_jellyous.mp3")
    else:
        if x == "heart.6":
            pygame.mixer.music.load("heartpt.6.mp3")
            pygame.mixer.music.play("heartpt.6.mp3")
    play(loops = 0, start = 0.0, fade_ms = 0)
    
def functions():
    for song in range():
        y = input("What would you like to do?")
        if y == "pause" or "stop":
            pygame.mixer.music.pause("")
        if y == "":


import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

tk.Label(window, text="Top", bg="lightpurple").pack(fill="x")
tk.Label(window, text="Middle", bg="lightblue").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

window.mainloop()

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=5)

import tkinter as tk

window = tk.Tk()
window.title("Sign Up")

tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(window, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
email_entry = tk.Entry(window)
email_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(window, text="Submit").grid(row=2, column=0, columnspan=2, pady=10)

window.mainloop()