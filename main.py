from tkinter import *

window = Tk()
window.geometry("300x200")
window.title("Miles to Kilometer")
# window.configure(bg="black")
window.config(padx=20, pady=20)

def miles_to_kilometers():
    """Converts miles to kilometers"""
    mile = float(miles_entry.get())
    kilometer = mile * 1.60934
    kilometer = round(kilometer, 2)
    kilometer_label.config(text=f"{kilometer}")


miles_entry = Entry(width=10)
miles_entry.grid(row = 0, column = 1)

miles = Label(window, text="Miles",font=("Arial",14,"bold"))
miles.grid(column=2, row=0)

is_equal_to = Label(window, text="is equal to",font=("Arial",10,"bold"))
is_equal_to.grid(column=0, row=1)

kilometer_label = Label(window, text="0")
kilometer_label.grid(row = 1, column = 1)

kilometers = Label(window, text="Kilometer",font=("Arial",14,"bold"))
kilometers.grid(column=2, row=1)

calculate = Button(text="Calculate", fg="black",command=miles_to_kilometers)
calculate.grid(column = 1, row = 2)




mainloop()