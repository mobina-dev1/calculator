import customtkinter as ctk
import math
import winsound

ctk.set_appearance_mode("Light")

app = ctk.CTk()
app.geometry("350x490")
app.title("Calculator")
app.resizable(False, False)
app.configure(bg= "#fff5f8")

Entry = ctk.CTkEntry(app, width= 330, height=80, border_color= "#ffb6c1", font=("Fredoka One", 35, "bold"), state="readonly", justify = "right")
Entry.grid(row=0, column=0, columnspan=4, padx= 10, pady=(10, 5))

error_flag= False
max_length = 15

# Add a number to the entry
def add_number(number):
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    if len(Entry.get()) < max_length:
        Entry.insert("end", str(number))
    elif len(Entry.get())>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add + to the entry
def add_plus():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in ".+-x÷" :
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "+")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add - to the entry
def add_minus():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in ".+-x÷":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "-")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add × to the entry
def add_multiply():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in ".+-x÷(":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "x")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add ÷ to the entry
def add_division():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in ".+-x÷(":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "÷")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add power(^()) to the entry
def add_power():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in ".+-x÷(":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "^(")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add / to the entry
def add_dot():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in "+-x÷()":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", ".")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add ( and ) to the entry
def add_paranthese():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in "+-x÷" :
        Entry.insert("end", "(")
    elif display[-1] in ".":
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", ")")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add sin to the entry
def add_sin():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if len(display) == 0:
        Entry.insert("end", "sin(")
    else:
        if display[-1] in ")" or display[-1].isdigit():
            Entry.insert("end", "xsin(")
        elif len(display) >= max_length:
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        else:
            Entry.insert("end", "sin(")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add cos to the entry
def add_cos():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if len(display) == 0:
        Entry.insert("end", "cos(")
    else:
        if display[-1] in ")" or display[-1].isdigit():
            Entry.insert("end", "xcos(")
        elif len(display) >= max_length:
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        else:
            Entry.insert("end", "cos(")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

# Add percent(%) to the entry
def add_percent():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display == "" or display[-1] in "+-x÷(." :
        pass
    elif len(display)>= max_length:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  
    else:
        Entry.insert("end", "%")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

#Add √ to the entry
def add_sqrt():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if len(display) == 0:
        Entry.insert("end", "√(")
    else:
        if display[-1] in ")" or display[-1].isdigit():
            Entry.insert("end", "x√(")
        elif len(display) >= max_length:
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        else:
            Entry.insert("end", "√(")
    Entry.xview_moveto(1)
    Entry.configure(state="readonly")

#Clear the entry
def clear_entry():
    global error_flag
    Entry.configure(state="normal")
    Entry.delete(0, "end")
    Entry.configure(state="readonly")
    error_flag = False

#Remove the last charcter the entry
def backspace_entry():
    global error_flag
    if error_flag:
        return
    Entry.configure(state="normal")
    display = Entry.get()
    if display != "":
        if display.endswith("^(") or display.endswith("√("):
            Entry.delete(len(display)-2, "end")
        elif display.endswith("sin(") or display.endswith("cos("):
            Entry.delete(len(display)-4, "end")
        else:
            Entry.delete(len(display)-1, "end")
    Entry.configure(state="readonly")

#Show the result in the entry
def calculate_result():
    try:
        equation = Entry.get()
        equation = equation.replace("x", "*").replace("÷","/").replace("^","**").replace("√","math.sqrt").replace("√","math.sqrt").replace("sin","math.sin").replace("cos","math.cos").replace("%","/100")
        result = eval(equation)
        Entry.configure(state="normal")
        Entry.delete(0,"end")
        Entry.insert("end", result)
        Entry.configure(state="readonly")

    except Exception:
        global error_flag
        Entry.configure(state="normal")
        Entry.delete(0, "end")
        Entry.insert("end", "Error")
        Entry.configure(state="readonly")
        error_flag = True

PercentButton = ctk.CTkButton(app, text="%", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_percent)
PercentButton.grid(row= 1, column= 0, padx=(10,0), pady=(2,0))
SinButton = ctk.CTkButton(app, text="sin", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_sin)
SinButton.grid(row= 1, column= 1, padx=(2,0), pady=(2,0))
CosButton = ctk.CTkButton(app, text="cos", width=75, height=60, font=("Arial", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_cos)
CosButton.grid(row= 1, column= 2, padx=(2,0), pady=(2,0))
BackspaceButton = ctk.CTkButton(app, text="Del", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff4d6d", 
                                text_color="black", hover_color= "#d32545", command=backspace_entry)
BackspaceButton.grid(row= 1, column= 3, padx=(2,10), pady=2)

ParenthesisButton = ctk.CTkButton(app, text="()", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_paranthese)
ParenthesisButton.grid(row= 2, column= 0, padx=(10,0), pady=(2,0))
PowerButton = ctk.CTkButton(app, text="xʸ", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_power)
PowerButton.grid(row= 2, column= 1, padx=(2,0), pady=(2,0))
SqrtButton = ctk.CTkButton(app, text="√", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_sqrt)
SqrtButton.grid(row= 2, column= 2, padx=(2,0), pady=(2,0))
ClearButton = ctk.CTkButton(app, text="C", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff4d6d", 
                                text_color="black", hover_color= "#d32545", command=clear_entry)
ClearButton.grid(row= 2, column= 3, padx=(2,10), pady=2)

NumberSevenButton = ctk.CTkButton(app, text="7", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(7))
NumberSevenButton.grid(row= 3, column= 0, padx=(10,0), pady=(2,0))
NumberEightButton = ctk.CTkButton(app, text="8", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(8))
NumberEightButton.grid(row= 3, column= 1, padx=(2,0), pady=(2,0))
NumberNineButton = ctk.CTkButton(app, text="9", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(9))
NumberNineButton.grid(row= 3, column= 2, padx=(2,0), pady=(2,0))
AddButton = ctk.CTkButton(app, text="+", width=75, height=60, font=("Fredoka One", 20, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command=add_plus)
AddButton.grid(row=3, column=3, padx=(2,10), pady=2)

NumberFourButton = ctk.CTkButton(app, text="4", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(4))
NumberFourButton.grid(row= 4, column= 0, padx=(10,0), pady=(2,0))
NumberFiveButton = ctk.CTkButton(app, text="5", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(5))
NumberFiveButton.grid(row= 4, column= 1, padx=(2,0), pady=(2,0))
NumberSixButton = ctk.CTkButton(app, text="6", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(6))
NumberSixButton.grid(row= 4, column= 2, padx=(2,0), pady=(2,0))
MinusButton = ctk.CTkButton(app, text="-", width=75, height=60, font=("Fredoka One", 20, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command=add_minus)
MinusButton.grid(row=4, column=3, padx=(2,10), pady=2)


NumberOneButton = ctk.CTkButton(app, text="1", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(1))
NumberOneButton.grid(row= 5, column= 0, padx=(10,0), pady=(2,0))
NumberTwoButton = ctk.CTkButton(app, text="2", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(2))
NumberTwoButton.grid(row= 5, column= 1, padx=(2,0), pady=(2,0))
NumberThreeButton = ctk.CTkButton(app, text="3", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(3))
NumberThreeButton.grid(row= 5, column= 2, padx=(2,0), pady=(2,0))
MultiplyButton = ctk.CTkButton(app, text="x", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command=add_multiply)
MultiplyButton.grid(row=5, column=3, padx=(2,10), pady=2)

DecimalPointsButton = ctk.CTkButton(app, text=".", width=75, height=60, font=("Arial", 22, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command= add_dot)
DecimalPointsButton.grid(row= 6, column= 0, padx=(10,0), pady=(2,0))
NumberZeroButton = ctk.CTkButton(app, text="0", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ffc0cb", 
                                text_color="black", hover_color= "#fb9faf", command= lambda: add_number(0))
NumberZeroButton.grid(row= 6, column= 1, padx=(2,0), pady=(2,0))
DivisionButton = ctk.CTkButton(app, text="÷", width=75, height=60, font=("Fredoka One", 18, "bold"), fg_color="#ff819d", 
                                text_color="black", hover_color= "#db596f", command=add_division)
DivisionButton.grid(row= 6, column= 2, padx=(2,0), pady=(2,0))
ResultButton = ctk.CTkButton(app, text="=", width=75, height=60, font=("Fredoka One", 22, "bold"), fg_color="#ff4d6d", 
                                text_color="black", hover_color= "#d32545", command=calculate_result)
ResultButton.grid(row= 6, column= 3, padx=(2,10), pady=2)
app.mainloop()
