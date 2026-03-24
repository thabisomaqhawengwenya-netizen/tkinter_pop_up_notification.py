import tkinter

button_values =[
    ["AC","+/-","%","/"],
    ["7","8","9","*"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["0",".","="]
]

right_symbols = ["+","-","*","/","="]
top_symbols = ["AC","+/-","%"]

row_count = len(button_values)#5
column_count = len(button_values[0])#4

color_light_gray = "#D4D4D2"
color_BLACK = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

#window setup
window = tkinter.Tk()
window.title("Calculator")
window.geometry("400x500")
window.resizable(False,False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame,text="0",font=("Arial",30),bg=color_BLACK,fg=color_white)

label.grid(row = 0,column = 0)

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        buttom = tkinter.Button(frame, text=value, font=("Arial",30), 
                                width=column_count-1, height =1,
                                command=lambda value=value: button_clicked(value))
        buttom.grid(row=row+1,column=column)


frame.pack()

def button_clicked(value):
    pass

window.mainloop()