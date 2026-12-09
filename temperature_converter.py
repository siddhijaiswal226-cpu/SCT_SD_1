import tkinter as tk
from tkinter import messagebox, ttk


def convert_temperature(value: float, unit: str) -> dict[str, float]:
    """Convert a temperature value from `unit` into Celsius, Fahrenheit, and Kelvin."""
    unit = unit.lower()

    if unit == "celsius":
        celsius = value
    elif unit == "fahrenheit":
        celsius = (value - 32.0) * 5.0 / 9.0
    elif unit == "kelvin":
        celsius = value - 273.15
    else:
        raise ValueError(f"Unsupported unit: {unit}")

    # Absolute zero is -273.15 °C (0 K)
    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 °C / 0 K).")

    fahrenheit = (celsius * 9.0 / 5.0) + 32.0
    kelvin = celsius + 273.15

    return {
        "Celsius": celsius,
        "Fahrenheit": fahrenheit,
        "Kelvin": kelvin,
    }


class TemperatureConverterApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Temperature Converter — Task 01 (SD)")
        self.root.geometry("430x320")
        self.root.resizable(False, False)
        self.root.configure(padx=20, pady=18)

        title_label = tk.Label(
            root,
            text="Celsius • Fahrenheit • Kelvin Converter",
            font=("Segoe UI", 13, "bold"),
        )
        title_label.pack(pady=(0, 14))

        input_frame = tk.Frame(root)
        input_frame.pack(fill="x", pady=4)

        tk.Label(input_frame, text="Enter Temperature:", font=("Segoe UI", 10)).grid(
            row=0, column=0, sticky="w", padx=(0, 10), pady=6
        )
        self.temp_entry = ttk.Entry(input_frame, font=("Segoe UI", 10), width=18)
        self.temp_entry.grid(row=0, column=1, sticky="ew", pady=6)
        self.temp_entry.focus()

        tk.Label(input_frame, text="Input Scale:", font=("Segoe UI", 10)).grid(
            row=1, column=0, sticky="w", padx=(0, 10), pady=6
        )
        self.unit_var = tk.StringVar(value="Celsius")
        self.unit_combo = ttk.Combobox(
            input_frame,
            textvariable=self.unit_var,
            values=["Celsius", "Fahrenheit", "Kelvin"],
            state="readonly",
            font=("Segoe UI", 10),
            width=16,
        )
        self.unit_combo.grid(row=1, column=1, sticky="ew", pady=6)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=12)

        convert_btn = ttk.Button(
            btn_frame, text="Convert", command=self.handle_convert
        )
        convert_btn.pack(side="left", padx=6)

        clear_btn = ttk.Button(btn_frame, text="Clear", command=self.handle_clear)
        clear_btn.pack(side="left", padx=6)

        self.result_box = tk.LabelFrame(
            root, text="Converted Values", padx=14, pady=10, font=("Segoe UI", 10, "bold")
        )
        self.result_box.pack(fill="both", expand=True)

        self.c_var = tk.StringVar(value="Celsius (°C): —")
        self.f_var = tk.StringVar(value="Fahrenheit (°F): —")
        self.k_var = tk.StringVar(value="Kelvin (K): —")

        tk.Label(self.result_box, textvariable=self.c_var, font=("Segoe UI", 10)).pack(
            anchor="w", pady=2
        )
        tk.Label(self.result_box, textvariable=self.f_var, font=("Segoe UI", 10)).pack(
            anchor="w", pady=2
        )
        tk.Label(self.result_box, textvariable=self.k_var, font=("Segoe UI", 10)).pack(
            anchor="w", pady=2
        )

        self.root.bind("<Return>", lambda _event: self.handle_convert())

    def handle_convert(self) -> None:
        raw_value = self.temp_entry.get().strip()
        if not raw_value:
            messagebox.showwarning("Missing Input", "Please enter a temperature value.")
            return

        try:
            value = float(raw_value)
            results = convert_temperature(value, self.unit_var.get())
        except ValueError as exc:
            messagebox.showerror("Invalid Input", str(exc))
            return

        self.c_var.set(f"Celsius (°C): {results['Celsius']:.2f} °C")
        self.f_var.set(f"Fahrenheit (°F): {results['Fahrenheit']:.2f} °F")
        self.k_var.set(f"Kelvin (K): {results['Kelvin']:.2f} K")

    def handle_clear(self) -> None:
        self.temp_entry.delete(0, tk.END)
        self.c_var.set("Celsius (°C): —")
        self.f_var.set("Fahrenheit (°F): —")
        self.k_var.set("Kelvin (K): —")
        self.temp_entry.focus()


if __name__ == "__main__":
    app_root = tk.Tk()
    TemperatureConverterApp(app_root)
    app_root.mainloop()
