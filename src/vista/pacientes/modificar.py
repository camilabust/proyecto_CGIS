import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.formulario import (
    seccion, campo, combo, boton_primario, boton_secundario, lbl_estado
)
from vista.componentes.estilos import C, FUENTE
from esquemas.paciente_schema import GENEROS


class ModificarPaciente:
    """Se usa en Toplevel; al_guardar se llama al éxito."""

    def __init__(self, parent: tk.Widget, ctrl_pac, paciente: dict,
                 al_guardar: Callable):
        self.ctrl      = ctrl_pac
        self.paciente  = paciente
        self.al_guardar = al_guardar

        self.frame = tk.Frame(parent, background=C["panel"], padx=24, pady=20)
        self.frame.pack(fill=tk.BOTH, expand=True)
        self._construir()

    def _construir(self):
        p = self.frame
        tk.Label(p, text="Modificar Paciente", font=(FUENTE, 14, "bold"),
                 background=C["panel"], foreground=C["primario"]).pack(anchor="w")
        ttk.Separator(p).pack(fill=tk.X, pady=10)

        seccion(p, "Datos personales")
        self.v_nombre    = campo(p, "Nombre")
        self.v_apellidos = campo(p, "Apellidos")
        self.v_genero    = combo(p, "Género", list(GENEROS))
        self.v_fecha     = campo(p, "Fecha nacimiento (DD/MM/AAAA)")

        # Prerellenar con datos actuales
        self.v_nombre.set(self.paciente.get("nombre", ""))
        self.v_apellidos.set(self.paciente.get("apellidos", ""))
        self.v_genero.set(self.paciente.get("genero", ""))
        self.v_fecha.set(self.paciente.get("fecha_nacimiento", ""))

        ttk.Separator(p).pack(fill=tk.X, pady=10)
        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X)
        boton_primario(zona, "✔ Guardar", self._guardar).pack(side=tk.LEFT)
        boton_secundario(zona, "✕ Cancelar", self.al_guardar).pack(side=tk.LEFT, padx=8)
        self.lbl = lbl_estado(zona)
        self.lbl.pack(side=tk.LEFT, padx=12)

    def _guardar(self):
        datos = {
            "nombre":           self.v_nombre.get().strip()    or None,
            "apellidos":        self.v_apellidos.get().strip()  or None,
            "genero":           self.v_genero.get()             or None,
            "fecha_nacimiento": self.v_fecha.get().strip()      or None,
        }
        ok, msg, _ = self.ctrl.modificar(self.paciente["_id"], datos)
        if ok:
            messagebox.showinfo("Actualizado", msg)
            self.al_guardar()
        else:
            self.lbl.config(text=f"✗ {msg}", foreground=C["peligro"])
