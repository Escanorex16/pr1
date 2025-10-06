import tkinter as tk

def btn_click(item):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(item))

def btn_clear():
    entry.delete(0, tk.END)

def btn_equal():
    try:
        result = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Hata")

root = tk.Tk()
root.title("Hesap Makinesi")
root.configure(bg="#FFD1DC")  # Açık pembe arka plan

entry = tk.Entry(root, width=20, font=('Arial', 18), borderwidth=2, relief="ridge", justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('C', 5, 0)
]

for (text, row, col) in buttons:
    if text == '=':
        action = btn_equal
    elif text == 'C':
        action = btn_clear
    else:
        action = lambda x=text: btn_click(x)
    tk.Button(root, text=text, width=5, height=2, font=('Arial', 14), command=action, bg="#FFE4EC").grid(row=row, column=col, padx=5, pady=5)

root.mainloop()