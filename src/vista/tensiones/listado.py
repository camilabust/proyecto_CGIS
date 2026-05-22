import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.tabla import Tabla
from vista.componentes.formulario import titulo_pagina, boton_primario, boton_peligro, boton_secundario
from vista.componentes.estilos import C, FUENTE


COLS = [
    {"id": "_id", "titulo": "ID", "ancho": 90, "stretch": False, "ocultar_id": True},
    {"id": "id_paciente", "titulo": "Paciente", "ancho": 140, "stretch": False, "ocultar_id": True},
    {"id": "fecha", "titulo": "Fecha", "ancho": 130, "stretch": False, "anchor": "center"},
    {"id": "sistolica", "titulo": "Sistólica", "ancho": 90, "stretch": False, "anchor": "center"},
    {"id": "diastolica", "titulo": "Diastólica", "ancho": 90, "stretch": False, "anchor": "center"},
    {"id": "valor_en_rango", "titulo": "En rango", "ancho": 90, "stretch": False, "anchor": "center"},
    {"id": "estado", "titulo": "Estado", "ancho": 110, "stretch": False, "anchor": "center"},
    {"id": "descripcion", "titulo": "Descripción", "ancho": 260},
]


class ListadoTensiones:
    def __init__(self, parent: tk.Widget, ctrl_ten, navegar: Callable):
        self.ctrl    = ctrl_ten
        self.navegar = navegar
        self._sel: dict | None = None

        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=28, pady=20)
        self._construir()
        self._cargar()

    def _construir(self):
        p = self.frame

        cab = tk.Frame(p, background=C["panel"])
        cab.pack(fill=tk.X, pady=(0, 8))
        titulo_pagina(cab, "Tomas de Tensión")
        boton_primario(cab, "+ Nueva toma", lambda: self.navegar("ten_alta")).pack(side=tk.RIGHT)

        ttk.Separator(p).pack(fill=tk.X)

        self.lbl_total = tk.Label(p, text="", font=(FUENTE, 9),
                                   background=C["panel"], foreground=C["texto_sub"])
        self.lbl_total.pack(anchor="w", pady=6)

        self.tabla = Tabla(p, COLS,
                           al_seleccionar=self._al_sel,
                           al_doble_clic=self._modificar)
        self.tabla.frame.pack(fill=tk.BOTH, expand=True)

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
            # Convertir booleano a texto legible
            for d in (datos or []):
                d["valor_en_rango"] = "✔ Sí" if d.get("valor_en_rango") else "✗ No"
            self.tabla.cargar(datos or [])
            self.lbl_total.config(text=msg)
        else:
            messagebox.showerror("Error", msg)

    def _al_sel(self, fila):
        self._sel = fila
        self.btn_mod.config(state=tk.NORMAL)
        self.btn_baj.config(state=tk.NORMAL)

    def _modificar(self, _=None):
        if not self._sel:
            return
        from vista.tensiones.modificar import ModificarTension
        top = tk.Toplevel()
        top.title("Modificar toma")
        top.geometry("580x520")
        top.grab_set()
        ModificarTension(top, self.ctrl, self._sel,
                         al_guardar=lambda: (top.destroy(), self._cargar()))

    def _baja(self):
        if not self._sel:
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar esta toma de tensión?"):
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
