from tkinter import *
window = Tk()
window.title("Length Converter")
window.geometry("350x200")
def convert():
    try:
        meters = float(entry.get())
        cm = meters * 100
        mm = meters * 1000
        km = meters / 1000
        label_cm.config(text=f"Centimeters: {cm}")
        label_mm.config(text=f"Millimeters: {mm}")
        label_km.config(text=f"Kilometers: {km}")
    except ValueError:
        label_cm.config(text="Invalid input!")
        label_mm.config(text="")
        label_km.config(text="")
Label(window, text="Enter length in meters:").pack(pady=5)
entry = Entry(window)
entry.pack(pady=5)
Button(window, text="Convert", command=convert).pack(pady=10)
label_cm = Label(window, text="")
label_cm.pack()
label_mm = Label(window, text="")
label_mm.pack()
label_km = Label(window, text="")
label_km.pack()
window.mainloop()
