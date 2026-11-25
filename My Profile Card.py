from tkinter import *
window = Tk()
window.title("My profile Card")
window.geometry("400x380")

title = Label(window, text= "My Profile Card", fg= "white", bg= "purple", width=40)
title.grid(row=0, column=0, columnspan=0, padx=10, pady=10)

name_lable = Label(window, text="Name:", fg="black", bg="white")
name_lable.grid(row=1, column=0, padx=10, pady=5)

name_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
name_entry.grid =Entry(row=1, column=1, padx=10, pady=5)

hobby_lable = Label(window, text="Hobby:", fg="black", bg="white")
hobby_lable.grid(row=2, column=0, padx=10, pady=5)

hobby_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
hobby_entry.grid =Entry(row=2, column=1, padx=10, pady=5)

about_frame = Frame(window, relife=RAISED, borderwidth=3)
about_frame.grid(row=3, colum=0, columnspan=2, padx=10, pady=5)

about_lable = Label(about_frame, text= "About me:")
about_lable.pack()

about_text = Text(about_frame, fg='green', bg='lightyellow', width=40, height=4)
about_text.pack()

submit = Button(window, text='Show My Card', bg='purple', fg='white', width=20)
submit.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()