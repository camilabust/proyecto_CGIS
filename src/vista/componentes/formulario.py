"""
Helpers reutilizables para construir formularios en Tkinter.
Reducen el código repetitivo en las vistas de alta y modificación.
"""

import tkinter as tk
from tkinter import ttk
from vista.componentes.estilos import C, FUENTE


def seccion(parent: tk.Widget, titulo: str) -> None:
    """Encabezado de sección dentro de un formulario."""
    tk.Frame(parent, height=8, background=C["panel"]).pack()
    tk.Label(parent, text=titulo, font=(FUENTE, 10, "bold"),
             background=C["panel"], foreground=C["primario"]).pack(anchor="w")
    ttk.Separator(parent, orient="horizontal").pack(fill=tk.X, pady=(2, 8))


def campo(parent: tk.Widget, label: str, requerido: bool = False) -> tk.StringVar:
    """Fila etiqueta + Entry. Devuelve StringVar."""
    fila = tk.Frame(parent, background=C["panel"])
    fila.pack(fill=tk.X, pady=3)
    sufijo = " *" if requerido else ""
    tk.Label(fila, text=f"{label}{sufijo}", width=22, anchor="e",
             background=C["panel"], foreground=C["texto"],
             font=(FUENTE, 9)).pack(side=tk.LEFT, padx=(0, 10))
    var = tk.StringVar()
    ttk.Entry(fila, textvariable=var).pack(side=tk.LEFT, fill=tk.X, expand=True)
    return var


def combo(parent: tk.Widget, label: str, valores: list[str],
          requerido: bool = False) -> tk.StringVar:
    """Fila etiqueta + Combobox. Devuelve StringVar."""
    fila = tk.Frame(parent, background=C["panel"])
    fila.pack(fill=tk.X, pady=3)
    sufijo = " *" if requerido else ""
    tk.Label(fila, text=f"{label}{sufijo}", width=22, anchor="e",
             background=C["panel"], foreground=C["texto"],
             font=(FUENTE, 9)).pack(side=tk.LEFT, padx=(0, 10))
    var = tk.StringVar()
    ttk.Combobox(fila, textvariable=var, values=valores,
                 state="readonly").pack(side=tk.LEFT)
    return var


def texto_area(parent: tk.Widget, label: str, filas: int = 3) -> tk.Text:
    """Fila etiqueta + Text. Devuelve widget Text."""
    fila = tk.Frame(parent, background=C["panel"])
    fila.pack(fill=tk.X, pady=3)
    tk.Label(fila, text=label, width=22, anchor="ne",
             background=C["panel"], foreground=C["texto"],
             font=(FUENTE, 9), pady=4).pack(side=tk.LEFT, padx=(0, 10))
    txt = tk.Text(fila, height=filas, font=(FUENTE, 9),
                  relief="flat", highlightthickness=1,
                  highlightbackground=C["borde"])
    txt.pack(side=tk.LEFT, fill=tk.X, expand=True)
    return txt


def boton_primario(parent: tk.Widget, texto: str, cmd) -> tk.Button:
    return tk.Button(parent, text=texto, font=(FUENTE, 10, "bold"),
                     background=C["acento"], foreground="white",
                     relief="flat", cursor="hand2", padx=14, pady=7,
                     command=cmd)


def boton_secundario(parent: tk.Widget, texto: str, cmd) -> tk.Button:
    return tk.Button(parent, text=texto, font=(FUENTE, 10),
                     background=C["fondo"], foreground=C["texto"],
                     relief="flat", cursor="hand2", padx=12, pady=7,
                     command=cmd)


def boton_peligro(parent: tk.Widget, texto: str, cmd) -> tk.Button:
    return tk.Button(parent, text=texto, font=(FUENTE, 10, "bold"),
                     background=C["peligro"], foreground="white",
                     relief="flat", cursor="hand2", padx=14, pady=7,
                     command=cmd)


def lbl_estado(parent: tk.Widget) -> tk.Label:
    """Label reutilizable para mostrar mensajes de éxito/error."""
    lbl = tk.Label(parent, text="", font=(FUENTE, 9),
                   background=C["panel"])
    return lbl


def titulo_pagina(parent: tk.Widget, texto: str) -> None:
    tk.Label(parent, text=texto, font=(FUENTE, 18, "bold"),
             background=C["panel"], foreground=C["primario"]).pack(anchor="w")
