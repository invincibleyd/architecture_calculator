"""Main launcher for Architectural Calculation Suite"""
import tkinter as tk
from tkinter import ttk
from brick_calculator import BrickCalculatorFrame
from rainwater import RainwaterFrame
from concrete_mix import ConcreteMixFrame
from cost_estimator import CostEstimatorFrame
from structural_load import StructuralLoadFrame

class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Architectural Calculation Suite')
        self.geometry('900x620')
        self._build_ui()

    def _build_ui(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        sidebar = ttk.Frame(self, padding=(8,8))
        sidebar.grid(column=0, row=0, sticky='ns')
        ttk.Label(sidebar, text='Tools', font=('Segoe UI', 11, 'bold')).pack(pady=6)
        buttons = [
            ('Brick Calculator', BrickCalculatorFrame),
            ('Rainwater Harvesting', RainwaterFrame),
            ('Concrete Mix', ConcreteMixFrame),
            ('Cost Estimator', CostEstimatorFrame),
            ('Structural Load', StructuralLoadFrame)
        ]
        self.content_container = ttk.Frame(self, padding=(10,10))
        self.content_container.grid(column=1, row=0, sticky='nsew')
        self.active_frame = None
        for (label, frame_cls) in buttons:
            b = ttk.Button(sidebar, text=label, width=22, command=lambda c=frame_cls: self.show_frame(c))
            b.pack(pady=4)
        self.show_frame(BrickCalculatorFrame)

    def show_frame(self, frame_cls):
        if self.active_frame is not None:
            self.active_frame.destroy()
        self.active_frame = frame_cls(self.content_container)
        self.active_frame.pack(fill='both', expand=True)

if __name__ == '__main__':
    app = Application()
    app.mainloop()
