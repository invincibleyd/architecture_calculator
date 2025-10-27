"""Cost estimator and GUI frame"""
from typing import Dict
def calculate_cost(area_m2: float, rate_per_m2: float, breakdown: Dict[str, float] = None):
    total = area_m2 * rate_per_m2
    if breakdown:
        parts = {k: total * v for k, v in breakdown.items()}
    else:
        parts = {}
    return {'total_cost': total, 'breakdown': parts}

import tkinter as tk
from tkinter import ttk
from utils import float_or_raise, pretty_number

class CostEstimatorFrame(ttk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self._build()

    def _build(self):
        ttk.Label(self, text='Building Cost Estimator', font=('Segoe UI', 12, 'bold')).grid(column=0, row=0, columnspan=4, pady=6)
        ttk.Label(self, text='Floor area (m²)').grid(column=0, row=1, sticky='w')
        self.entry_area = ttk.Entry(self); self.entry_area.insert(0, '100'); self.entry_area.grid(column=1, row=1)
        ttk.Label(self, text='Rate (₹/m²)').grid(column=0, row=2, sticky='w')
        self.entry_rate = ttk.Entry(self); self.entry_rate.insert(0, '1500'); self.entry_rate.grid(column=1, row=2)
        self.result_var = tk.StringVar(value='Total cost: -')
        ttk.Button(self, text='Calculate', command=self.on_calc).grid(column=0, row=3, pady=8)
        ttk.Label(self, textvariable=self.result_var).grid(column=1, row=3, columnspan=3, sticky='w')

    def on_calc(self):
        try:
            area = float_or_raise(self.entry_area.get())
            rate = float_or_raise(self.entry_rate.get())
            out = calculate_cost(area, rate)
            self.result_var.set(f"Total cost = ₹{pretty_number(out['total_cost'])}")
        except Exception as e:
            self.result_var.set(f"Error: {e}")
