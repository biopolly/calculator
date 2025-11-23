from tkinter import *
from PIL import Image, ImageTk
import math

def btn_click(item):
    global expression
    try:
        input_field['state'] = 'normal'
        
        if item == '√':  
            result = str(math.sqrt(float(expression)))
            input_field.delete(0, END)
            input_field.insert(END, result)
            expression = result
        elif item == 'x²':  
            result = str(float(expression) ** 2)
            input_field.delete(0, END)
            input_field.insert(END, result)
            expression = result
        else:
            expression += item
            input_field.insert(END, item)

            if item == '=':
                result = str(eval(expression[:-1]))
                input_field.insert(END, result)
                expression = ""
        
        input_field['state'] = "readonly"

    except ZeroDivisionError:
        input_field.delete(0, END)
        input_field.insert(0, ' Ошибка деления на 0')

    except SyntaxError:
        input_field.delete(0, END)
        input_field.insert(0, 'Ошибка')


def bt_clear():
    global expression
    input_field['state'] = 'normal'
    input_field.delete(0, END)
    input_field['state'] = "readonly"
    expression = ""



def key_press(event):
    key = event.char
    
    
    if key in '0123456789+-*/.':
        btn_click(key)
    
    elif event.keysym == 'Return' or key == '\r':
        btn_click('=')
    
    elif event.keysym == 'BackSpace':
        bt_clear()
    
    elif event.keysym == 'Escape':
        bt_clear()


root = Tk()
root.geometry("300x400")
root.resizable(0, 0)
root.title("Калькулятор")


root.bind('<Key>', key_press)
root.focus_set()


image = Image.open(r"C:\Users\admin\Downloads\c5b79893-a833-544b-b44d-cdf12c392ddf.jpg")  
photo = ImageTk.PhotoImage(image.resize((60, 60)))

bg_color = "#ECC7E1"
root.configure(bg=bg_color)

frame_input = Frame(root, bg=bg_color)
frame_input.grid(row=0, column=0, columnspan=5, sticky="nsew")
input_field = Entry(frame_input, font='Arial 15 bold', width=24)
input_field.pack(fill=BOTH)

buttons = (('7', '8', '9', '/', '√'),
           ('4', '5', '6', '*', 'x²'),
           ('1', '2', '3', '-', 'C'),
           ('0', '.', '=', '+', ''))

expression = ''

for row in range(4):
    for col in range(5):
        text = buttons[row][col]
        if text:
            if text == 'C':
                Button(root, image=photo, text=text, compound="center", 
                       command=bt_clear, font=('Arial', 12), width=50, height=60).grid(
                    row=row+2, column=col, sticky="nsew", padx=1, pady=1)
            else:
                Button(root, image=photo, text=text, compound="center",
                       command=lambda row=row, col=col: btn_click(buttons[row][col]), 
                       font=('Arial', 12), width=50, height=60).grid(
                    row=row+2, column=col, sticky="nsew", padx=1, pady=1)

root.mainloop()