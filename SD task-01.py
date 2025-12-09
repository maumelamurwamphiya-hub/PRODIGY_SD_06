import tkinter as tk
from tkinter import ttk, messagebox

def convert_temperature():
    try:
        raw = entry_value.get().strip()
        if raw == "":
            raise ValueError("Please enter a number.")
        value = float(raw)
        unit = combo_unit.get().strip().lower()

        if unit == "celsius":
            fahrenheit = (value * 9.0/5.0) + 32.0
            kelvin = value + 273.15
            result_text = f"{value:.2f}°C = {fahrenheit:.2f}°F, {kelvin:.2f} K"

        elif unit == "fahrenheit":
            celsius = (value - 32.0) * 5.0/9.0
            kelvin = celsius + 273.15
            result_text = f"{value:.2f}°F = {celsius:.2f}°C, {kelvin:.2f} K"

        elif unit == "kelvin":
            celsius = value - 273.15
            fahrenheit = (celsius * 9.0/5.0) + 32.0
            result_text = f"{value:.2f} K = {celsius:.2f}°C, {fahrenheit:.2f}°F"

        else:
            messagebox.showerror("Error", "Invalid unit selected.")
            return

        label_result.config(text=result_text)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("420x160")
root.resizable(False, False)

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

# Input field
ttk.Label(frame, text="Enter temperature:").grid(row=0, column=0, sticky="w")
entry_value = ttk.Entry(frame, width=18)
entry_value.grid(row=1, column=0, pady=6, sticky="w")
entry_value.focus()

# Unit selection
ttk.Label(frame, text="Select unit:").grid(row=0, column=1, padx=(12,0), sticky="w")
combo_unit = ttk.Combobox(frame, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly", width=10)
combo_unit.grid(row=1, column=1, padx=(12,0), sticky="w")
combo_unit.current(0)

# Convert button
btn_convert = ttk.Button(frame, text="Convert", command=convert_temperature)
btn_convert.grid(row=1, column=2, padx=12)

# Result label
label_result = ttk.Label(frame, text="", font=("Arial", 11))
label_result.grid(row=2, column=0, columnspan=3, pady=(12,0), sticky="w")

# Bind Enter key
root.bind("<Return>", lambda event: convert_temperature())

root.mainloop()
