import tkinter as tk

window = tk.Tk()
window.title("Length Converter")
window.geometry("300x200")

def convert_length():
    inches = entry_inches.get()
    if inches.isdigit():
        cm = float(inches) * 2.54
        result_label.config(text=f"{cm} cm")
    else:
        result_label.config(text="Enter a valid number")

label_inches = tk.Label(window, text="Enter length in inches:")
label_inches.pack(pady=5)

entry_inches = tk.Entry(window)
entry_inches.pack(pady=5)

convert_btn = tk.Button(window, text="Convert", command=convert_length)
convert_btn.pack(pady=10)

result_label = tk.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
