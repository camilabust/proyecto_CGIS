"""
Estilos y paleta de colores centralizada.
Solo se importa aquí; el resto de la vista usa las constantes.
"""

import tkinter as tk
from tkinter import ttk

# Paleta institucional
C = {
    "fondo":        "#F1F5F9",
    "panel":        "#FFFFFF",
    "menu_bg":      "#1E293B",
    "menu_activo":  "#0F172A",
    "primario":     "#1D4ED8",
    "acento":       "#3B82F6",
    "exito":        "#16A34A",
    "peligro":      "#DC2626",
    "advertencia":  "#D97706",
    "texto":        "#1E293B",
    "texto_sub":    "#64748B",
    "borde":        "#E2E8F0",
    "cabecera_bg":  "#1E3A5F",
}

FUENTE        = "Segoe UI"
FUENTE_MONO   = "Consolas"


def aplicar_estilos(root: tk.Tk) -> None:
    """Configura ttk.Style globalmente."""
    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("TFrame",      background=C["fondo"])
    style.configure("Panel.TFrame", background=C["panel"])

    style.configure("TLabel",
                    background=C["fondo"],
                    foreground=C["texto"],
                    font=(FUENTE, 10))
    style.configure("Panel.TLabel",
                    background=C["panel"],
                    foreground=C["texto"],
                    font=(FUENTE, 10))
    style.configure("Titulo.TLabel",
                    background=C["panel"],
                    foreground=C["primario"],
                    font=(FUENTE, 17, "bold"))
    style.configure("Sub.TLabel",
                    background=C["panel"],
                    foreground=C["texto_sub"],
                    font=(FUENTE, 9))

    style.configure("TEntry",
                    fieldbackground="white",
                    foreground=C["texto"],
                    padding=5)

    style.configure("Treeview",
                    background="white",
                    foreground=C["texto"],
                    rowheight=30,
                    fieldbackground="white",
                    font=(FUENTE, 9))
    style.configure("Treeview.Heading",
                    background=C["primario"],
                    foreground="white",
                    font=(FUENTE, 9, "bold"),
                    relief="flat")
    style.map("Treeview",
              background=[("selected", C["acento"])],
              foreground=[("selected", "white")])

    style.configure("TScrollbar",
                    troughcolor=C["fondo"],
                    background=C["borde"])

    style.configure("TCombobox",
                    fieldbackground="white",
                    foreground=C["texto"],
                    padding=4)
