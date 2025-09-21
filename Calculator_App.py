''' CALCULATOR APP  '''

from tkinter import *
root = Tk()
root.title('Calculator App')
root.resizable(False, False)

def btn_click(value):
    global data
    data = data + str(value)
    input_text.set(data)
    
def btn_equal():
    global data
    try:
        result = str(eval(data))
        input_text.set(result)
        data = result
    except:
        input_text.set("Error")
        data = ""
        
def btn_clear():
    global data
    data = ""
    input_text.set("")

data = ""
input_text = StringVar()

# input frame
input_frame = Frame(root, highlightbackground='black', highlightthickness=1)
input_frame.pack(side=TOP, fill="both")

# input field (display)
input_field = Entry(
    input_frame, 
    textvariable=input_text, 
    bg='white', 
    justify=RIGHT, 
    font=('times', 28, 'bold')
)
input_field.pack(ipady=20, fill="both")   # increased height + full width

# button frame
btn_frame = Frame(root, bg='#2e2e2e')
btn_frame.pack(fill="both")

# configure grid to expand evenly
for i in range(5):
    btn_frame.rowconfigure(i, weight=1)
for j in range(4):
    btn_frame.columnconfigure(j, weight=1)

# first row
clear = Button(btn_frame, command=btn_clear, text='C', font=('times', 16, 'bold'), bg='#555555', fg='white')
clear.grid(row=0, column=0, columnspan=3, sticky="nsew", padx=1, pady=1)
divide = Button(btn_frame, command=lambda: btn_click('/'), text='÷', font=('times', 16, 'bold'), bg='#ff9f0a', fg='white')
divide.grid(row=0, column=3, sticky="nsew", padx=1, pady=1)

# second row
seven = Button(btn_frame, command=lambda: btn_click(7), text='7', font=('times', 16, 'bold'), bg='#808080', fg='white')
seven.grid(row=1, column=0, sticky="nsew", padx=1, pady=1)
eight = Button(btn_frame, command=lambda: btn_click(8), text='8', font=('times', 16, 'bold'), bg='#808080', fg='white')
eight.grid(row=1, column=1, sticky="nsew", padx=1, pady=1)
nine = Button(btn_frame, command=lambda: btn_click(9), text='9', font=('times', 16, 'bold'), bg='#808080', fg='white')
nine.grid(row=1, column=2, sticky="nsew", padx=1, pady=1)
multiply = Button(btn_frame, command=lambda: btn_click('*'), text='×', font=('times', 16, 'bold'), bg='#ff9f0a', fg='white')
multiply.grid(row=1, column=3, sticky="nsew", padx=1, pady=1)

# third row
four = Button(btn_frame, command=lambda: btn_click(4), text='4', font=('times', 16, 'bold'), bg='#808080', fg='white')
four.grid(row=2, column=0, sticky="nsew", padx=1, pady=1)
five = Button(btn_frame, command=lambda: btn_click(5), text='5', font=('times', 16, 'bold'), bg='#808080', fg='white')
five.grid(row=2, column=1, sticky="nsew", padx=1, pady=1)
six = Button(btn_frame, command=lambda: btn_click(6), text='6', font=('times', 16, 'bold'), bg='#808080', fg='white')
six.grid(row=2, column=2, sticky="nsew", padx=1, pady=1)
plus = Button(btn_frame, command=lambda: btn_click('+'), text='+', font=('times', 16, 'bold'), bg='#ff9f0a', fg='white')
plus.grid(row=2, column=3, sticky="nsew", padx=1, pady=1)

# fourth row
one = Button(btn_frame, command=lambda: btn_click(1), text='1', font=('times', 16, 'bold'), bg='#808080', fg='white')
one.grid(row=3, column=0, sticky="nsew", padx=1, pady=1)
two = Button(btn_frame, command=lambda: btn_click(2), text='2', font=('times', 16, 'bold'), bg='#808080', fg='white')
two.grid(row=3, column=1, sticky="nsew", padx=1, pady=1)
three = Button(btn_frame, command=lambda: btn_click(3), text='3', font=('times', 16, 'bold'), bg='#808080', fg='white')
three.grid(row=3, column=2, sticky="nsew", padx=1, pady=1)
minus = Button(btn_frame, command=lambda: btn_click('-'), text='-', font=('times', 16, 'bold'), bg='#ff9f0a', fg='white')
minus.grid(row=3, column=3, sticky="nsew", padx=1, pady=1)

# fifth row
zero = Button(btn_frame, command=lambda: btn_click(0), text='0', font=('times', 16, 'bold'), bg='#808080', fg='white')
zero.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=1, pady=1)
dot = Button(btn_frame, command=lambda: btn_click('.'), text='.', font=('times', 16, 'bold'), bg='#808080', fg='white')
dot.grid(row=4, column=2, sticky="nsew", padx=1, pady=1)
equal = Button(btn_frame, command=btn_equal, text='=', font=('times', 16, 'bold'), bg='#ff9f0a', fg='white')
equal.grid(row=4, column=3, sticky="nsew", padx=1, pady=1)

root.mainloop()
