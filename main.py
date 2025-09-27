from tkinter import *
from tkinter import messagebox
root = Tk()
root.geometry("200x200")
def msg():
    messagebox.showwarning("Alert", "Ur in me")
button = Button(root,text= "Be safe", command=msg)
button.pack()
root.mainloop()

window = Tk()
window.title("Event")
window.geometry
def handle_keypress(event):
    "Print what ever u want I just wanna get paid"
    print(event.char)
window.bind("<Key>", handle_keypress)
def handle_click():
    print("The button was clicker ofc")
button = Button(text = "ClCiK mE", command = handle_click)
button.pack()
window.mainloop()