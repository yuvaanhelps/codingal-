# import necessary libraries
from tkinter import *

# create the main window
root = Tk()
root.title("Event Handler")
root.geometry("100x100")
# event handler for keypress
def handle_keypress(event):
    """print the character associated to the key pressed"""
    print(event.char)

# bind the keypress event to handle_keypress 
root.bind("<Key>", handle_keypress)
# event handler for button click
def handle_click(event):
    print("\nthe button was clicked")
button = Button(text="Click Me")
button.pack()

# bind the button click  to handle_click 
button.bind("<Button-1>", handle_click)
# start the GUI event loop
root.mainloop()