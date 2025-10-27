"""Rainwater harvesting calculator and GUI frame"""
def calculate_rainwater(roof_area_m2: float, rainfall_mm: float, runoff_coeff: float = 0.85):
    rainfall_m = rainfall_mm / 1000.0
    volume_m3 = rainfall_m * roof_area_m2 * runoff_coeff
    liters = volume_m3 * 1000.0
    return {'volume_m3': volume_m3, 'liters': liters}

import tkinter as tk
from tkinter import ttk
from utils import float_or_raise, pretty_number

class RainwaterFrame(ttk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self._build()

    def _build(self):
        ttk.Label(self, text='Rainwater Harvesting Calculator', font=('Segoe UI', 12, 'bold')).grid(column=0, row=0, columnspan=4, pady=6)
        ttk.Label(self, text='Roof area (m²)').grid(column=0, row=1, sticky='w')
        self.entry_area = ttk.Entry(self); self.entry_area.insert(0, '100'); self.entry_area.grid(column=1, row=1)
        ttk.Label(self, text='Rainfall (mm)').grid(column=0, row=2, sticky='w')
        self.entry_rain = ttk.Entry(self); self.entry_rain.insert(0, '800'); self.entry_rain.grid(column=1, row=2)
        ttk.Label(self, text='Runoff coefficient').grid(column=0, row=3, sticky='w')
        self.entry_coeff = ttk.Entry(self); self.entry_coeff.insert(0, '0.85'); self.entry_coeff.grid(column=1, row=3)
        self.result_var = tk.StringVar(value='Collected: -')
        ttk.Button(self, text='Calculate', command=self.on_calc).grid(column=0, row=4, pady=8)
        ttk.Label(self, textvariable=self.result_var).grid(column=1, row=4, columnspan=2, sticky='w')

    def on_calc(self):
        try:
            area = float_or_raise(self.entry_area.get())
            rain = float_or_raise(self.entry_rain.get())
            coeff = float_or_raise(self.entry_coeff.get())
            out = calculate_rainwater(area, rain, coeff)
            self.result_var.set(f"Collected = {pretty_number(out['liters'])} liters/year (~{pretty_number(out['volume_m3'])} m³)")
        except Exception as e:
            self.result_var.set(f"Error: {e}")
