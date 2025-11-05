from tkinter import *

def check_strength():
    password = entry.get()
    length = len(password)
    if length == 0:
        result_label.config(text="Enter a password")
    elif length < 5:
        result_label.config(text="Weak Password")
    elif length < 9:
        result_label.config(text="Medium Password")
    else:
        result_label.config(text="Strong Password")

root = Tk()
root.title("Password Strength Checker")
root.geometry("200x200")

Label(root, text="Enter Password:").pack()
entry = Entry(root, show="*")
entry.pack()

Button(root, text="Check Strength", command=check_strength).pack()

result_label = Label(root, text="")
result_label.pack()

root.mainloop()