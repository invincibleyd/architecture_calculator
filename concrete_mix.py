"""Concrete mix (simplified) and GUI frame"""
def calculate_concrete_mix(grade: int, w_c_ratio: float, water_content: float,
                            sand_kg: float = None, agg_kg: float = None):
    cement = water_content / w_c_ratio
    if sand_kg is None or agg_kg is None:
        sand_kg = 650.0
        agg_kg = 1200.0
    return {
        'grade': grade,
        'cement_kg_per_m3': cement,
        'water_kg_per_m3': water_content,
        'sand_kg_per_m3': sand_kg,
        'coarse_agg_kg_per_m3': agg_kg
    }

import tkinter as tk
from tkinter import ttk
from utils import float_or_raise, int_or_raise, pretty_number

class ConcreteMixFrame(ttk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self._build()

    def _build(self):
        ttk.Label(self, text='Concrete Mix Design (Simplified)', font=('Segoe UI', 12, 'bold')).grid(column=0, row=0, columnspan=4, pady=6)
        ttk.Label(self, text='Grade (M)').grid(column=0, row=1, sticky='w')
        self.entry_grade = ttk.Entry(self); self.entry_grade.insert(0, '25'); self.entry_grade.grid(column=1, row=1)
        ttk.Label(self, text='Water-Cement ratio').grid(column=0, row=2, sticky='w')
        self.entry_wc = ttk.Entry(self); self.entry_wc.insert(0, '0.45'); self.entry_wc.grid(column=1, row=2)
        ttk.Label(self, text='Water content (kg/m³)').grid(column=0, row=3, sticky='w')
        self.entry_water = ttk.Entry(self); self.entry_water.insert(0, '186'); self.entry_water.grid(column=1, row=3)
        ttk.Label(self, text='Sand (kg/m³) [optional]').grid(column=0, row=4, sticky='w')
        self.entry_sand = ttk.Entry(self); self.entry_sand.insert(0, '650'); self.entry_sand.grid(column=1, row=4)
        ttk.Label(self, text='Coarse agg (kg/m³) [optional]').grid(column=0, row=5, sticky='w')
        self.entry_agg = ttk.Entry(self); self.entry_agg.insert(0, '1200'); self.entry_agg.grid(column=1, row=5)
        self.result_var = tk.StringVar(value='Mix: -')
        ttk.Button(self, text='Calculate', command=self.on_calc).grid(column=0, row=6, pady=8)
        ttk.Label(self, textvariable=self.result_var).grid(column=1, row=6, columnspan=3, sticky='w')

    def on_calc(self):
        try:
            grade = int_or_raise(self.entry_grade.get())
            wc = float_or_raise(self.entry_wc.get())
            water = float_or_raise(self.entry_water.get())
            sand = float_or_raise(self.entry_sand.get())
            agg = float_or_raise(self.entry_agg.get())
            out = calculate_concrete_mix(grade, wc, water, sand, agg)
            self.result_var.set(
                f"Cement = {pretty_number(out['cement_kg_per_m3'])} kg/m³, Water = {pretty_number(out['water_kg_per_m3'])} kg/m³, \n"+
                f"Sand = {pretty_number(out['sand_kg_per_m3'])} kg/m³, Agg = {pretty_number(out['coarse_agg_kg_per_m3'])} kg/m³"
            )
        except Exception as e:
            self.result_var.set(f"Error: {e}")
