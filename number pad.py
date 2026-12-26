#import necessary libraries
from tkinter import *
# create window
root = Tk()
root.title("Number Pad")
root.geometry("250x300")
#create a frame to organize the elements better
nums = [[9,8,7],[6,5,4],[3,2,1],['#',0,'*']]
for i in range(4):
    # configure the rows and columns of the grid
    root.grid_rowconfigure(i, weight=1, minsize = 50)
    root.grid_columnconfigure(i, weight=1, minsize = 75)
    for j in range(0,3):
        frame = Frame(master=root, relief=SUNKEN, borderwidth=1)
        frame.grid(row=i, column=j)
        label = Label(master=frame, text=nums[i][j],bg = '#d0efff')
        label.pack(padx=3, pady=3)
# start the GUI event loop
root.mainloop()        