import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.formulario import (
    titulo_pagina, seccion, campo, combo,
    boton_primario, boton_secundario, lbl_estado
)
from vista.componentes.estilos import C, FUENTE
from esquemas.paciente_schema import GENEROS


class AltaPaciente:
    def __init__(self, parent: tk.Widget, ctrl_pac, navegar: Callable):
        self.ctrl    = ctrl_pac
        self.navegar = navegar

        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=28, pady=20)
        self._construir()

    def _construir(self):
        p = self.frame
        titulo_pagina(p, "Nuevo Paciente")
        ttk.Separator(p).pack(fill=tk.X, pady=8)

        seccion(p, "Datos personales")
        self.v_nombre   = campo(p, "Nombre",            requerido=True)
        self.v_apellidos = campo(p, "Apellidos",         requerido=True)
        self.v_genero   = combo(p, "Género",  list(GENEROS), requerido=True)
        self.v_fecha = campo(p, "Fecha nacimiento (DD/MM/AAAA)", requerido=True)

        tk.Label(p, text="* Campos obligatorios", font=(FUENTE, 8, "italic"),
                 background=C["panel"], foreground=C["texto_sub"]).pack(anchor="w", pady=(8, 0))

        ttk.Separator(p).pack(fill=tk.X, pady=12)

        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X)
        boton_primario(zona, "✔ Guardar", self._guardar).pack(side=tk.LEFT)
        boton_secundario(zona, "✕ Cancelar",
                         lambda: self.navegar("pac_listado")).pack(side=tk.LEFT, padx=8)
        self.lbl = lbl_estado(zona)
        self.lbl.pack(side=tk.LEFT, padx=12)

    def _guardar(self):
        datos = {
            "nombre":           self.v_nombre.get().strip(),
            "apellidos":        self.v_apellidos.get().strip(),
            "genero":           self.v_genero.get(),
            "fecha_nacimiento": self.v_fecha.get().strip(),
        }
        ok, msg, _ = self.ctrl.alta(datos)
        if ok:
            messagebox.showinfo("Registrado", msg)
            self.navegar("pac_listado")
        else:
            self.lbl.config(text=f"✗ {msg}", foreground=C["peligro"])
