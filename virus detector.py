# import necessary libraries
from tkinter import *
from tkinter import messagebox
#create window
root = Tk()
root.title("Virus Detector")
root.geometry("200x200")
# function for displaring warning message
# this will be called when the button is clicked
def msg():
    messagebox.showwarning("Alert", "Virus Detected!")
# adding button widget to window
button = Button(root,text="Scan for Viruses", command=msg)
button.place(x=40,y=80)
# entering main event loop
root.mainloop()