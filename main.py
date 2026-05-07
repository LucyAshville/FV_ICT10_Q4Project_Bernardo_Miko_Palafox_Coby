from pyscript import document, display
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt

classmates = []

# Attendance data
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
FILE = "attendance.txt"
default_data = [2, 0, 7, 4, 9]
data = default_data.copy()

def load_data():
    global data
    try:
        with open(FILE, "r") as f:
            content = f.read().strip()
            if content:
                data = list(map(int, content.split(",")))
            else:
                data = default_data.copy()
    except:
        data = default_data.copy()

def save_data():
    with open(FILE, "w") as f:
        f.write(",".join(map(str, data)))

def add_classmate(event=None):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value
    
    if name and section and subject:
        classmates.append({"name": name, "section": section, "subject": subject})
        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""
        display_list()

def display_list(event=None):
    output = document.getElementById("output")
    if not classmates:
        output.innerHTML = "No classmates added yet."
    else:
        html = "<ul>"
        for c in classmates:
            html += f"<li style='padding: 5px 0; border-bottom: 1px solid #ddd;'>"
            html += f"Hi! I am {c['name']} from {c['section']}. My favorite subject is {c['subject']}."
            html += "</li>"
        html += "</ul>"
        output.innerHTML = html

def load_photos():
    activities = [
        {"img": "image_ecd6fa.jpg", "desc": "Halloween/Cosplay Party - Grade 10 Amethyst"},
        {"img": "image_ecd6d7.jpg", "desc": "Classroom Activity and teacher presentation"},
        {"img": "image_ecd6b8.jpg", "desc": "Recognition Day - Awarding Ceremony"},
        {"img": "image_ecd67e.jpg", "desc": "Merry Christmas - Our Class Holiday Party"}
    ]
    
    gallery = document.getElementById("gallery")
    if gallery:
        gallery.innerHTML = "" 
        for item in activities:
            card = document.createElement("div")
            card.className = "photo-card"
            
            img = document.createElement("img")
            img.src = item["img"]
            img.style.width = "100%"
            img.style.borderRadius = "10px"
            
            cap = document.createElement("p")
            cap.className = "caption"
            cap.innerText = item["desc"]
            
            card.appendChild(img)
            card.appendChild(cap)
            gallery.appendChild(card)

load_data()
load_photos()

if not classmates:
    classmates = [
        {"name": "Kristine", "section": "Amethyst", "subject": "Math"},
        {"name": "Jean", "section": "Amethyst", "subject": "Science"},
        {"name": "Hariette", "section": "Amethyst", "subject": "English"},
        {"name": "Jubilee", "section": "Amethyst", "subject": "Math"},
        {"name": "Vivian", "section": "Amethyst", "subject": "History"}
    ]
    display_list()