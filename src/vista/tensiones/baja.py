"""
Vista de baja de toma de tensión (Toplevel independiente).
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.formulario import boton_peligro, boton_secundario
from vista.componentes.estilos import C, FUENTE


class BajaTension:
    def __init__(self, parent: tk.Widget, ctrl_ten, tension: dict,
                 al_confirmar: Callable):
        self.ctrl       = ctrl_ten
        self.tension    = tension
        self.al_confirmar = al_confirmar

        self.frame = tk.Frame(parent, background=C["panel"], padx=28, pady=24)
        self.frame.pack(fill=tk.BOTH, expand=True)
        self._construir()

    def _construir(self):
        p = self.frame
        tk.Label(p, text="⚠", font=(FUENTE, 36),
                 background=C["panel"], foreground=C["advertencia"]).pack()
        tk.Label(p, text="¿Eliminar esta toma de tensión?",
                 font=(FUENTE, 13, "bold"),
                 background=C["panel"], foreground=C["texto"]).pack(pady=8)

        info = (f"Fecha: {self.tension.get('fecha', '-')}  |  "
                f"Sistólica: {self.tension.get('sistolica')}  |  "
                f"Diastólica: {self.tension.get('diastolica')}")
        tk.Label(p, text=info, font=(FUENTE, 10),
                 background=C["panel"], foreground=C["texto_sub"]).pack()

        ttk.Separator(p).pack(fill=tk.X, pady=14)
        zona = tk.Frame(p, background=C["panel"])
        zona.pack()
        boton_peligro(zona, "✗ Eliminar", self._confirmar).pack(side=tk.LEFT, padx=8)
        boton_secundario(zona, "← Cancelar", self.al_confirmar).pack(side=tk.LEFT)

    def _confirmar(self):
        ok, msg, _ = self.ctrl.baja(self.tension["_id"])
        if ok:
            messagebox.showinfo("Eliminado", msg)
            self.al_confirmar()
        else:
            messagebox.showerror("Error", msg)
