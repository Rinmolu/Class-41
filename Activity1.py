# Importing necessary libraries for GUI, message boxes, and image handling
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

# Setup Root Window
window = Tk()
window.title("Top Level Window")
window.geometry("400x300")

def topwindow():
    top = Toplevel()
    top.geometry("180x200")
    l2 = Label(top,text = "This Is The Top Level Window.")
    l2.pack()
    top.mainloop()

l = Label(window,text = "This Is The Rootwindow")
btn = Button(window,text = "Click Here To Open Another Window", command  = topwindow)
l.pack()
btn.pack()

window.mainloop()
    