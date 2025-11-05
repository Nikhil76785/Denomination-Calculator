from tkinter import *

window = Tk()
window.geometry("400x300")
window.title("Main")

def topwin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("Top Level")
    l2 = Label(top, text="This is a Top level window")
    l2.pack()
    top.mainloop()

l = Label(window, text="This is a root window")
btn = Button(window, text="Click here to open another window", command=topwin)
l.pack()
btn.pack()

window.mainloop()