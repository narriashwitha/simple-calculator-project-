from tkinter import *

# ==============================
# PROFESSIONAL GUI CALCULATOR
# ==============================

# Create Main Window
root = Tk()
root.title("Professional Calculator")
root.geometry("500x700")
root.configure(bg="#1e1e1e")

# Allow maximize/minimize
root.resizable(True, True)

# ==============================
# VARIABLES
# ==============================

expression = ""

# ==============================
# DISPLAY AREA
# ==============================

# Display Frame
display_frame = Frame(
    root,
    bg="#1e1e1e",
    bd=10,
    relief=RIDGE
)

display_frame.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=15,
    pady=20,
    sticky="nsew"
)

# Input Operation (Top Line)
operation_label = Label(
    display_frame,
    text="",
    anchor="e",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 22)
)

operation_label.pack(fill=BOTH)

# Result Output (Bottom Line)
result_label = Label(
    display_frame,
    text="",
    anchor="e",
    bg="#1e1e1e",
    fg="#00ff99",
    font=("Arial", 38, "bold")
)

result_label.pack(fill=BOTH)

# ==============================
# FUNCTIONS
# ==============================

# Add numbers/operators
def press(value):
    global expression

    expression = expression + str(value)

    operation_label.config(text=expression)

# Calculate Result
def equal():
    global expression

    try:
        result = str(eval(expression))

        result_label.config(text="= " + result)

    except:
        result_label.config(text="Error")

# Clear Everything
def clear():
    global expression

    expression = ""

    operation_label.config(text="")
    result_label.config(text="")

# Remove One Character
def backspace():
    global expression

    expression = expression[:-1]

    operation_label.config(text=expression)

# ==============================
# BUTTON STYLE
# ==============================

btn_font = ("Arial", 24, "bold")

number_bg = "#3b3b3b"
operator_bg = "#ff9500"

# ==============================
# BUTTONS
# ==============================

# Row 1
Button(root, text="7", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(7)).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

Button(root, text="8", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(8)).grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

Button(root, text="9", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(9)).grid(row=1, column=2, sticky="nsew", padx=5, pady=5)

Button(root, text="/", font=btn_font, bg=operator_bg, fg="white",
       command=lambda: press("/")).grid(row=1, column=3, sticky="nsew", padx=5, pady=5)

# Row 2
Button(root, text="4", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(4)).grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

Button(root, text="5", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(5)).grid(row=2, column=1, sticky="nsew", padx=5, pady=5)

Button(root, text="6", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(6)).grid(row=2, column=2, sticky="nsew", padx=5, pady=5)

Button(root, text="*", font=btn_font, bg=operator_bg, fg="white",
       command=lambda: press("*")).grid(row=2, column=3, sticky="nsew", padx=5, pady=5)

# Row 3
Button(root, text="1", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(1)).grid(row=3, column=0, sticky="nsew", padx=5, pady=5)

Button(root, text="2", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(2)).grid(row=3, column=1, sticky="nsew", padx=5, pady=5)

Button(root, text="3", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(3)).grid(row=3, column=2, sticky="nsew", padx=5, pady=5)

Button(root, text="-", font=btn_font, bg=operator_bg, fg="white",
       command=lambda: press("-")).grid(row=3, column=3, sticky="nsew", padx=5, pady=5)

# Row 4
Button(root, text="0", font=btn_font, bg=number_bg, fg="white",
       command=lambda: press(0)).grid(row=4, column=0, sticky="nsew", padx=5, pady=5)

Button(root, text="⌫", font=btn_font, bg="#555555", fg="white",
       command=backspace).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)

Button(root, text="C", font=btn_font, bg="red", fg="white",
       command=clear).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)

Button(root, text="+", font=btn_font, bg=operator_bg, fg="white",
       command=lambda: press("+")).grid(row=4, column=3, sticky="nsew", padx=5, pady=5)

# Row 5
Button(root, text="=", font=btn_font, bg="green", fg="white",
       command=equal).grid(
           row=5,
           column=0,
           columnspan=4,
           sticky="nsew",
           padx=5,
           pady=5
       )

# ==============================
# RESPONSIVE GRID
# ==============================

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# ==============================
# RUN APPLICATION
# ==============================

root.mainloop()