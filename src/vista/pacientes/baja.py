"""
Vista de baja de paciente como Toplevel independiente.
La baja desde el listado llama directamente al controlador;
esta clase existe para cumplir la estructura solicitada y puede
usarse cuando se quiera un flujo de confirmación dedicado.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.formulario import boton_peligro, boton_secundario
from vista.componentes.estilos import C, FUENTE


class BajaPaciente:
    def __init__(self, parent: tk.Widget, ctrl_pac, paciente: dict,
                 al_confirmar: Callable):
        self.ctrl        = ctrl_pac
        self.paciente    = paciente
        self.al_confirmar = al_confirmar

        self.frame = tk.Frame(parent, background=C["panel"], padx=28, pady=24)
        self.frame.pack(fill=tk.BOTH, expand=True)
        self._construir()

    def _construir(self):
        p = self.frame
        tk.Label(p, text="⚠", font=(FUENTE, 36),
                 background=C["panel"], foreground=C["advertencia"]).pack()
        tk.Label(p, text="¿Eliminar este paciente?",
                 font=(FUENTE, 14, "bold"),
                 background=C["panel"], foreground=C["texto"]).pack(pady=8)

        nombre = f"{self.paciente.get('nombre')} {self.paciente.get('apellidos')}"
        tk.Label(p, text=nombre, font=(FUENTE, 11),
                 background=C["panel"], foreground=C["primario"]).pack()

        ttk.Separator(p).pack(fill=tk.X, pady=14)

        zona = tk.Frame(p, background=C["panel"])
        zona.pack()
        boton_peligro(zona, "✗ Eliminar", self._confirmar).pack(side=tk.LEFT, padx=8)
        boton_secundario(zona, "← Cancelar", self.al_confirmar).pack(side=tk.LEFT)

    def _confirmar(self):
        ok, msg, _ = self.ctrl.baja(self.paciente["_id"])
        if ok:
            messagebox.showinfo("Eliminado", msg)
            self.al_confirmar()
        else:
            messagebox.showerror("Error", msg)
