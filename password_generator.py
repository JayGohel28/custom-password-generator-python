import random
import string
import tkinter as tk
from tkinter import messagebox, filedialog

def build_character_pool(types):
    pool = ''
    if 'upper' in types:
        pool += string.ascii_uppercase
    if 'lower' in types:
        pool += string.ascii_lowercase
    if 'digits' in types:
        pool += string.digits
    if 'symbols' in types:
        pool += string.punctuation
    return pool

def generate_password(length, pool, types):
    if not pool:
        return ""
    # Guarantee at least one from each selected type
    password = []
    for t in types:
        if t == 'upper':
            password.append(random.choice(string.ascii_uppercase))
        elif t == 'lower':
            password.append(random.choice(string.ascii_lowercase))
        elif t == 'digits':
            password.append(random.choice(string.digits))
        elif t == 'symbols':
            password.append(random.choice(string.punctuation))
    
    # Fill the rest randomly
    remaining = length - len(password)
    if remaining > 0:
        password += [random.choice(pool) for _ in range(remaining)]
    
    # Shuffle to randomize order
    random.shuffle(password)
    return ''.join(password)

def assess_strength(password, types):
    if not password:
        return "Invalid"
    length = len(password)
    type_count = len(types)
    if length < 8 or type_count < 2:
        return "Weak"
    elif length < 12 or type_count < 3:
        return "Medium"
    else:
        return "Strong"

def save_password(password):
    filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if filename:
        try:
            with open(filename, 'w') as f:
                f.write(password)
            messagebox.showinfo("Success", f"Password saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving password: {e}")

def generate():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length.")
        return
    
    types = []
    if upper_var.get():
        types.append('upper')
    if lower_var.get():
        types.append('lower')
    if digits_var.get():
        types.append('digits')
    if symbols_var.get():
        types.append('symbols')
    
    if not types:
        messagebox.showerror("Error", "You must select at least one character type.")
        return
    
    pool = build_character_pool(types)
    password = generate_password(length, pool, types)
    password_label.config(text=password)
    strength = assess_strength(password, types)
    strength_label.config(text=f"Strength: {strength}")

# GUI Setup
root = tk.Tk()
root.title("Password Generator")
root.configure(bg='black')

# Title
title_label = tk.Label(root, text="Password Generator", font=("Arial", 20, "bold"), bg='black', fg='yellow')
title_label.pack(pady=10)

# Length
length_frame = tk.Frame(root, bg='black')
length_frame.pack(pady=5)
length_label = tk.Label(length_frame, text="Password Length (min 4):", bg='black', fg='yellow')
length_label.pack(side=tk.LEFT)
length_entry = tk.Entry(length_frame, width=10)
length_entry.pack(side=tk.LEFT)

# Checkboxes
options_frame = tk.Frame(root, bg='black')
options_frame.pack(pady=10)

upper_var = tk.BooleanVar()
upper_check = tk.Checkbutton(options_frame, text="Uppercase Letters", variable=upper_var, bg='black', fg='yellow', selectcolor='black')
upper_check.pack(anchor=tk.W)

lower_var = tk.BooleanVar()
lower_check = tk.Checkbutton(options_frame, text="Lowercase Letters", variable=lower_var, bg='black', fg='yellow', selectcolor='black')
lower_check.pack(anchor=tk.W)

digits_var = tk.BooleanVar()
digits_check = tk.Checkbutton(options_frame, text="Numbers", variable=digits_var, bg='black', fg='yellow', selectcolor='black')
digits_check.pack(anchor=tk.W)

symbols_var = tk.BooleanVar()
symbols_check = tk.Checkbutton(options_frame, text="Special Symbols", variable=symbols_var, bg='black', fg='yellow', selectcolor='black')
symbols_check.pack(anchor=tk.W)

# Generate Button
generate_button = tk.Button(root, text="Generate Password", command=generate, bg='yellow', fg='black')
generate_button.pack(pady=10)

# Password Display
password_label = tk.Label(root, text="", font=("Courier", 14), bg='black', fg='yellow')
password_label.pack(pady=5)

# Strength
strength_label = tk.Label(root, text="", bg='black', fg='yellow')
strength_label.pack(pady=5)

# Save Button
save_button = tk.Button(root, text="Save Password", command=lambda: save_password(password_label.cget("text")), bg='yellow', fg='black')
save_button.pack(pady=10)

root.mainloop()