from tkinter import *
from PIL import Image, ImageGrab

def capture():
    x0 = canvas.winfo_rootx() + 4
    y0 = canvas.winfo_rooty() + 4
    x1 = x0 + canvas.winfo_width() - 7
    y1 = y0 + canvas.winfo_height() - 7
    
    im = ImageGrab.grab((x0, y0, x1, y1))
    im.save('mypic.png')

def savePosn(event):
    global lastx, lasty
    lastx, lasty = event.x, event.y

def addLine(event):
    canvas.create_line(lastx, lasty, event.x, event.y)
    savePosn(event)

def reset_canvas():
    canvas.delete("all")

root = Tk()

canvas = Canvas(root, width=241, height=241, bg='white')
canvas.bind("<Button-1>", savePosn)
canvas.bind("<B1-Motion>", addLine)
canvas.pack(padx=10, pady=10)

Button(root, text='Capture', command=capture).pack(side=LEFT, padx=5)
Button(root, text='Reset', command=reset_canvas).pack(side=LEFT, padx=5)

root.mainloop()



