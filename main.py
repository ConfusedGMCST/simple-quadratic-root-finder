from tkinter import *

import tkinter as tk
from tkinter import messagebox
from cmath import sqrt as csqrt
from math import sqrt

def quadFunc(a, b, c):
    discrim = b**2-(4*a*c)
    roots = []
    if discrim > 0:
        roots = [-(b/2*a) + sqrt(b**2-(4*a*c))/2*a, -(b/2*a) - sqrt(b**2-(4*a*c))/2*a]
        return f"{roots[0]}, {roots[1]}"
    elif discrim < 0:
        roots = [-(b/2*a) + csqrt(b**2-(4*a*c))/2*a, -(b/2*a) - csqrt(b**2-(4*a*c))/2*a]
        return f"{roots[0]}, {roots[1]}"
    else:
        roots = [-(b/2*a) + sqrt(b**2-(4*a*c))/2*a, -(b/2*a)]
        return f"{roots[0]}"
    

# thank you to ekansh for help with the tkinter setup (and the try catch setup of the get_entry_values func)

def get_entry_value():
    try:
        messagebox.showinfo("roots", quadFunc(float(entry1.get()), float(entry2.get()), float(entry3.get())))
    except ValueError as e:
        messagebox.showerror("Input Error", "Please check your input.")
    except Exception as e:
        messagebox.showerror("Unexpected Error", "An unexpected error occurred")

root = Tk()

root.title("Quadratic Roots Calculator")
# root.geometry("400x350")
label = Label(root, text="Welcome! Please enter values (a, b, c) below.")

label.pack(padx=10, pady=10)

entry1 = tk.Entry(root, width=50)
entry1.pack(padx=10, pady=10)
entry1.insert(0, "A")

entry2 = tk.Entry(root, width=50)
entry2.pack(padx=10, pady=10)
entry2.insert(0, "B")

entry3 = tk.Entry(root, width=50)
entry3.pack(padx=10, pady=10)
entry3.insert(0, "C")

button = tk.Button(root, text="Submit All", command=get_entry_value)
button.pack(padx=10, pady=5)

root.mainloop()