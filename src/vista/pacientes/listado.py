import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.tabla import Tabla
from vista.componentes.formulario import titulo_pagina, boton_primario, boton_peligro, boton_secundario
from vista.componentes.estilos import C, FUENTE


COLS = [
    {"id": "_id", "titulo": "ID", "ancho": 90, "stretch": False, "ocultar_id": True},
    {"id": "nombre", "titulo": "Nombre", "ancho": 150},
    {"id": "apellidos", "titulo": "Apellidos", "ancho": 220},
    {"id": "genero", "titulo": "Género", "ancho": 100, "stretch": False, "anchor": "center"},
    {"id": "fecha_nacimiento", "titulo": "Nacimiento", "ancho": 120, "stretch": False, "anchor": "center"},
]


class ListadoPacientes:
    def __init__(self, parent: tk.Widget, ctrl_pac, navegar: Callable):
        self.ctrl    = ctrl_pac
        self.navegar = navegar
        self._sel: dict | None = None

        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=28, pady=20)
        self._construir()
        self._cargar()

    def _construir(self):
        p = self.frame

        # Encabezado
        cab = tk.Frame(p, background=C["panel"])
        cab.pack(fill=tk.X, pady=(0, 8))
        titulo_pagina(cab, "Pacientes")
        boton_primario(cab, "+ Nuevo", lambda: self.navegar("pac_alta")).pack(side=tk.RIGHT)

        ttk.Separator(p).pack(fill=tk.X)

        # Contador
        self.lbl_total = tk.Label(p, text="", font=(FUENTE, 9),
                                   background=C["panel"], foreground=C["texto_sub"])
        self.lbl_total.pack(anchor="w", pady=6)

        # Tabla
        self.tabla = Tabla(
    p,
    COLS,
    al_seleccionar=self._al_sel,
    al_doble_clic=self._modificar,
    altura=18
)
        self.tabla.frame.pack(fill=tk.BOTH, expand=True)

        # Acciones
        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X, pady=10)

        self.btn_mod = boton_secundario(zona, "✎ Modificar", self._modificar)
        self.btn_mod.pack(side=tk.LEFT)
        self.btn_mod.config(state=tk.DISABLED)

        self.btn_baj = boton_peligro(zona, "✗ Eliminar", self._baja)
        self.btn_baj.pack(side=tk.LEFT, padx=8)
        self.btn_baj.config(state=tk.DISABLED)

        boton_secundario(zona, "↺ Actualizar", self._cargar).pack(side=tk.RIGHT)

    def _cargar(self):
        ok, msg, datos = self.ctrl.listar()
        if ok:
            self.tabla.cargar(datos or [])
            self.lbl_total.config(text=msg)
        else:
            messagebox.showerror("Error", msg)

    def _al_sel(self, fila: dict):
        self._sel = fila
        self.btn_mod.config(state=tk.NORMAL)
        self.btn_baj.config(state=tk.NORMAL)

    def _modificar(self, _fila=None):
        if not self._sel:
            return
        from vista.pacientes.modificar import ModificarPaciente
        top = tk.Toplevel()
        top.title("Modificar paciente")
        top.geometry("520x400")
        top.grab_set()
        ModificarPaciente(top, self.ctrl, self._sel,
                          al_guardar=lambda: (top.destroy(), self._cargar()))

    def _baja(self):
        if not self._sel:
            return
        nombre = f"{self._sel.get('nombre')} {self._sel.get('apellidos')}"
        if not messagebox.askyesno("Confirmar", f"¿Eliminar a '{nombre}'?"):
            return
        ok, msg, _ = self.ctrl.baja(self._sel["_id"])
        if ok:
            messagebox.showinfo("OK", msg)
            self._sel = None
            self.btn_mod.config(state=tk.DISABLED)
            self.btn_baj.config(state=tk.DISABLED)
            self._cargar()
        else:
            messagebox.showerror("Error", msg)
