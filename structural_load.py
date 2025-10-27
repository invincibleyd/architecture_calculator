"""Structural load (wind) and GUI frame"""
def calculate_wind_load(v_mps: float, area_m2: float, cp: float = 0.8, k: float = 1.0):
    wind_load = 0.6 * (v_mps ** 2) * area_m2 * cp * k
    return {'wind_load_N': wind_load}

import tkinter as tk
from tkinter import ttk
from utils import float_or_raise, pretty_number

class StructuralLoadFrame(ttk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self._build()

    def _build(self):
        ttk.Label(self, text='Structural Load Calculator (Wind)', font=('Segoe UI', 12, 'bold')).grid(column=0, row=0, columnspan=4, pady=6)
        ttk.Label(self, text='Wind speed (m/s)').grid(column=0, row=1, sticky='w')
        self.entry_v = ttk.Entry(self); self.entry_v.insert(0, '47'); self.entry_v.grid(column=1, row=1)
        ttk.Label(self, text='Face area (m²)').grid(column=0, row=2, sticky='w')
        self.entry_a = ttk.Entry(self); self.entry_a.insert(0, '50'); self.entry_a.grid(column=1, row=2)
        ttk.Label(self, text='Pressure coeff (Cp)').grid(column=0, row=3, sticky='w')
        self.entry_cp = ttk.Entry(self); self.entry_cp.insert(0, '0.8'); self.entry_cp.grid(column=1, row=3)
        ttk.Label(self, text='Factor K').grid(column=0, row=4, sticky='w')
        self.entry_k = ttk.Entry(self); self.entry_k.insert(0, '1'); self.entry_k.grid(column=1, row=4)
        self.result_var = tk.StringVar(value='Wind load: -')
        ttk.Button(self, text='Calculate', command=self.on_calc).grid(column=0, row=5, pady=8)
        ttk.Label(self, textvariable=self.result_var).grid(column=1, row=5, columnspan=3, sticky='w')

    def on_calc(self):
        try:
            v = float_or_raise(self.entry_v.get())
            a = float_or_raise(self.entry_a.get())
            cp = float_or_raise(self.entry_cp.get())
            k = float_or_raise(self.entry_k.get())
            out = calculate_wind_load(v, a, cp, k)
            self.result_var.set(f"Wind load = {pretty_number(out['wind_load_N'])} N (~{pretty_number(out['wind_load_N']/1000)} kN)")
        except Exception as e:
            self.result_var.set(f"Error: {e}")
