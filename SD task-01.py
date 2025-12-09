
import re
import tkinter as tk
from tkinter import ttk, messagebox

ABS_ZERO = {
    "celsius": -273.15,
    "fahrenheit": -459.67,
    "kelvin": 0.0
}

def parse_input(raw, combo_unit_value):
    raw = raw.strip()
    if not raw:
        raise ValueError("Please enter a temperature (e.g. 32, 100C, 273 K).")

    # Try to detect a unit suffix in the input (e.g. "32C", "100 F", "273 K", "1.0e2K")
    m = re.match(r'^\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s*([°º]?\s*[cCfFkK]|celsius|fahrenheit|kelvin)?\s*$', raw)
    if not m:
        raise ValueError("Input not recognized. Examples of valid input: 32, 100C, 273 K, -40F, 1.0e2K.")

    value_str, unit_part = m.group(1), m.group(2)
    try:
        value = float(value_str)
    except ValueError:
        raise ValueError("Could not parse the numeric temperature.")

    if unit_part:
        unit_part = unit_part.strip().lower()
        # normalize short forms to full names
        if unit_part.startswith('c'):
            unit = "celsius"
        elif unit_part.startswith('f'):
            unit = "fahrenheit"
        elif unit_part.startswith('k'):
            unit = "kelvin"
        else:
            unit = combo_unit_value  # fallback to combo selection
    else:
        unit = combo_unit_value

    return value, unit

def validate_physical_limits(value, unit):
    min_allowed = ABS_ZERO[unit]
    if value < min_allowed:
        raise ValueError(f"{unit.capitalize()} cannot be below {min_allowed} (absolute zero).")

def convert_temperature(event=None):
    try:
        raw = entry_value.get()
        combo_unit_value = combo_unit.get().strip().lower()
        value, unit = parse_input(raw, combo_unit_value)

        validate_physical_limits(value, unit)

        if unit == "celsius":
            fahrenheit = (value * 9.0/5.0) + 32.0
            kelvin = value + 273.15
            result_text = f"{value:.2f} °C = {fahrenheit:.2f} °F, {kelvin:.2f} K"

        elif unit == "fahrenheit":
            celsius = (value - 32.0) * 5.0/9.0
            validate_physical_limits(celsius, "celsius")  # derived check
            kelvin = celsius + 273.15
            result_text = f"{value:.2f} °F = {celsius:.2f} °C, {kelvin:.2f} K"

        elif unit == "kelvin":
            celsius = value - 273.15
            validate_physical_limits(celsius, "celsius")  # derived check
            fahrenheit = (celsius * 9.0/5.0) + 32.0
            result_text = f"{value:.2f} K = {celsius:.2f} °C, {fahrenheit:.2f} °F"

        else:
            raise ValueError("Invalid unit selected.")

        label_result.config(text=result_text)
        # enable Copy button when there's a result
        btn_copy.config(state="normal")

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))
        label_result.config(text="")
        btn_copy.config(state="disabled")

def clear_inputs():
    entry_value.delete(0, tk.END)
    combo_unit.current(0)
    label_result.config(text="")
    btn_copy.config(state="disabled")
    entry_value.focus()

def copy_result():
    text = label_result.cget("text")
    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Copied", "Result copied to clipboard.")
    else:
        messagebox.showwarning("No result", "There is no result to copy.")

# Create main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("480x180")
root.resizable(False, False)

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

# Input field
ttk.Label(frame, text="Enter temperature:").grid(row=0, column=0, sticky="w")
entry_value = ttk.Entry(frame, width=22)
entry_value.grid(row=1, column=0, pady=6, sticky="w")
entry_value.focus()

# Unit selection
ttk.Label(frame, text="Select unit (or include unit in input):").grid(row=0, column=1, padx=(12,0), sticky="w")
combo_unit = ttk.Combobox(frame, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly", width=12)
combo_unit.grid(row=1, column=1, padx=(12,0), sticky="w")
combo_unit.current(0)

# Convert button
btn_convert = ttk.Button(frame, text="Convert", command=convert_temperature)
btn_convert.grid(row=1, column=2, padx=8)

# Clear and Copy buttons
btn_clear = ttk.Button(frame, text="Clear", command=clear_inputs)
btn_clear.grid(row=1, column=3, padx=4)
btn_copy = ttk.Button(frame, text="Copy Result", command=copy_result, state="disabled")
btn_copy.grid(row=1, column=4, padx=4)

# Result label
label_result = ttk.Label(frame, text="", font=("Arial", 11))
label_result.grid(row=2, column=0, columnspan=5, pady=(12,0), sticky="w")

# Bind Enter key to entry only (avoid triggering while combobox open)
entry_value.bind("<Return>", convert_temperature)

root.mainloop()
