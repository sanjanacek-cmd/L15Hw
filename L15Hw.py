from tkinter import *
import random

# create window
window = Tk()
window.title("Password App")
window.geometry("400x300")
window.configure(bg="lightblue")

# heading
heading = Label(window, text="Random Password Generator",
                fg="red", bg="yellow", font=("Bodoni Mt", 20))
heading.place(x=40, y=20)

# label
label = Label(window, text="Click button to generate",
              bg="lightgreen", font=("Bodoni Mt", 14))
label.place(x=100, y=100)

# entry box
box = Entry(window, width=25)
box.place(x=120, y=150)

# function
def generate():
    chars = "ABC123"
    password = ""
    for i in range(6):
        password += random.choice(chars)
    box.delete(0, END)
    box.insert(0, password)

# button
btn = Button(window, text="Generate", command=generate)
btn.place(x=160, y=200)

window.mainloop()


















































