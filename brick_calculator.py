"""Brick calculator module and GUI frame"""
from typing import Dict
def calculate_bricks(wall_length: float, wall_height: float, wall_thickness: float,
                     brick_len: float, brick_brd: float, brick_hgt: float,
                     mortar_thick: float = 0.01) -> Dict:
    wall_volume = wall_length * wall_height * wall_thickness
    b_len_m = brick_len + mortar_thick
    b_brd_m = brick_brd + mortar_thick
    b_hgt_m = brick_hgt + mortar_thick
    brick_vol = b_len_m * b_brd_m * b_hgt_m
    bricks = wall_volume / brick_vol if brick_vol > 0 else 0
    bricks_with_wastage = bricks * 1.05
    return {
        'wall_volume_m3': wall_volume,
        'brick_volume_m3': brick_vol,
        'bricks_required': int(round(bricks_with_wastage))
    }

# GUI frame (Tkinter) - imported by main.py
import tkinter as tk
from tkinter import ttk
from utils import float_or_raise, pretty_number

class BrickCalculatorFrame(ttk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self._build()

    def _build(self):
        row = 0
        ttk.Label(self, text='Brick / Block Quantity Calculator', font=('Segoe UI', 12, 'bold')).grid(column=0, row=row, columnspan=4, pady=6)
        row += 1
        labels = [
            ('Wall length (m)', '5'),
            ('Wall height (m)', '3'),
            ('Wall thickness (m)', '0.23'),
            ('Brick length (m)', '0.19'),
            ('Brick breadth (m)', '0.09'),
            ('Brick height (m)', '0.09'),
            ('Mortar thickness (m)', '0.01')
        ]
        self.entries = {}
        for i, (lab, default) in enumerate(labels):
            ttk.Label(self, text=lab).grid(column=0, row=row, sticky='w', padx=4, pady=2)
            ent = ttk.Entry(self)
            ent.insert(0, default)
            ent.grid(column=1, row=row, padx=4, pady=2)
            self.entries[lab] = ent
            row += 1

        self.result_var = tk.StringVar(value='Bricks required: -')
        ttk.Button(self, text='Calculate', command=self.on_calculate).grid(column=0, row=row, pady=8)
        ttk.Label(self, textvariable=self.result_var, font=('Segoe UI', 10)).grid(column=1, row=row, columnspan=3, sticky='w')

    def on_calculate(self):
        try:
            vals = {k: float_or_raise(v.get()) for k, v in self.entries.items()}
            out = calculate_bricks(
                vals['Wall length (m)'], vals['Wall height (m)'], vals['Wall thickness (m)'],
                vals['Brick length (m)'], vals['Brick breadth (m)'], vals['Brick height (m)'],
                vals['Mortar thickness (m)']
            )
            self.result_var.set(f"Bricks required: {pretty_number(out['bricks_required'])} (incl. 5% wastage)")
        except Exception as e:
            self.result_var.set(f"Error: {e}")
