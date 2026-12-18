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
        "name" : "supa jellyous",
        "file" : supa_jellyous.mp3
        "album cover" : jellyous.webp
    },
    {
        "name" : "tian tian"
        "file" : tian_tian.mp3
        "album cover" : tiantian.jpg
    },
    {
        "name" : "heart pt.6"
        "file" : heartpt6.mp3
        "album cover" : 
    }
]
print(playlist[0]["name"])

def music():
    enumerate
    x = input("What do you want to do?")
    pygame.mixer.music[playlist]["name"][x]
    pygame.mixer.music.load("name")
    pygame.mixer.music.set_volume()
    pygame.mixer.music.play([playlist]["name"][x])
    pygame.mixer.music.pause([playlist]["name"][x])

    