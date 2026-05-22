"""
Componente Tabla reutilizable basado en ttk.Treeview.
"""

import tkinter as tk
from tkinter import ttk
from typing import Callable, Optional


class Tabla:
    def __init__(
        self,
        parent: tk.Widget,
        columnas: list[dict],
        al_seleccionar: Optional[Callable] = None,
        al_doble_clic: Optional[Callable] = None,
        altura: int = 16,
    ):
        self._columnas = columnas
        self._datos: list = []
        self._al_sel = al_seleccionar
        self._al_doble = al_doble_clic

        self.frame = ttk.Frame(parent, style="Panel.TFrame")

        ids = [c["id"] for c in columnas]

        self.tree = ttk.Treeview(
            self.frame,
            columns=ids,
            show="headings",
            height=altura,
            selectmode="browse",
        )

        for c in columnas:
            self.tree.heading(c["id"], text=c["titulo"], anchor=c.get("anchor", "w"))
            self.tree.column(
                c["id"],
                width=c.get("ancho", 120),
                minwidth=c.get("minwidth", 70),
                anchor=c.get("anchor", "w"),
                stretch=c.get("stretch", True),
            )

        sb_v = ttk.Scrollbar(self.frame, orient=tk.VERTICAL, command=self.tree.yview)
        sb_h = ttk.Scrollbar(self.frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=sb_v.set, xscrollcommand=sb_h.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        sb_v.grid(row=0, column=1, sticky="ns")
        sb_h.grid(row=1, column=0, sticky="ew")

        self.frame.grid_rowconfigure(0, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)

        self.tree.tag_configure("par", background="#F8FAFC")
        self.tree.tag_configure("impar", background="#FFFFFF")

        self.tree.bind("<<TreeviewSelect>>", self._on_sel)
        self.tree.bind("<Double-1>", self._on_doble)

    def cargar(self, datos: list[dict]) -> None:
        self._datos = datos

        for item in self.tree.get_children():
            self.tree.delete(item)

        for i, fila in enumerate(datos):
            valores = []
            for c in self._columnas:
                valor = fila.get(c["id"], "")
                if c.get("ocultar_id") and isinstance(valor, str):
                    valor = valor[:8] + "..."
                valores.append(valor)

            tag = "par" if i % 2 == 0 else "impar"
            self.tree.insert("", tk.END, iid=str(i), values=valores, tags=(tag,))

    def seleccionado(self) -> Optional[dict]:
        sel = self.tree.selection()
        if not sel:
            return None
        return self._datos[int(sel[0])]

    def _on_sel(self, _):
        fila = self.seleccionado()
        if self._al_sel and fila:
            self._al_sel(fila)

    def _on_doble(self, _):
        fila = self.seleccionado()
        if self._al_doble and fila:
            self._al_doble(fila)