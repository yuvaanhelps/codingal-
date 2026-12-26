# import necessary libraries
from tkinter import *

# create window
root = Tk()
root.title("Login App")
root.geometry("400x400")
# create a frame to organize the elements better
frame = Frame(master = root, height = 200 , width =360 , bg="#d0efff")
# add widgets
# add label
lbl1 = Label(frame, text="full name", bg = "#3895d3", fg = "white",width = 12)
lbl2 = Label(frame, text="email ID", bg = "#3895d3", fg = "white",width = 12)
lbl3 = Label(frame, text="password", bg = "#3895d3", fg = "white",width = 12)
# use entery widget to  create text boxes for users to enter details
name_entery = Entry(frame)
email_entery = Entry(frame)
password_entery = Entry(frame, show = "*")
# funnction to display message
def display():
    name = name_entery.get()
    greet ="hi " + name
    message= "\n congratulations for your new account!"
    textb

