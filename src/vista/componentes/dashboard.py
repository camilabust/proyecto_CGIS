import tkinter as tk
from tkinter import ttk
from typing import Callable
from vista.componentes.estilos import C, FUENTE


class Dashboard:
    def __init__(self, parent: tk.Widget, ctrl_pac, ctrl_ten, navegar: Callable):
        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=32, pady=24)
        self._construir(ctrl_pac, ctrl_ten, navegar)

    def _construir(self, ctrl_pac, ctrl_ten, navegar):
        p = self.frame

        tk.Label(p, text="Bienvenido a AppSanitaria",
                 font=(FUENTE, 20, "bold"),
                 background=C["panel"], foreground=C["primario"]).pack(anchor="w")
        tk.Label(p, text="Sistema de gestión sanitaria — Centro de atención primaria",
                 font=(FUENTE, 10),
                 background=C["panel"], foreground=C["texto_sub"]).pack(anchor="w")

        ttk.Separator(p).pack(fill=tk.X, pady=16)

        # Tarjetas de resumen
        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X)

        n_pac = 0
        n_ten = 0
        try:
            _, _, pacs = ctrl_pac.listar()
            _, _, tens = ctrl_ten.listar()
            n_pac = len(pacs) if pacs else 0
            n_ten = len(tens) if tens else 0
        except Exception:
            pass

        self._tarjeta(zona, "Pacientes registrados", str(n_pac), C["acento"],  0)
        self._tarjeta(zona, "Tomas de tensión",       str(n_ten), C["exito"],   1)

        ttk.Separator(p).pack(fill=tk.X, pady=16)

        tk.Label(p, text="Accesos rápidos",
                 font=(FUENTE, 12, "bold"),
                 background=C["panel"], foreground=C["texto"]).pack(anchor="w", pady=(0, 8))

        zona2 = tk.Frame(p, background=C["panel"])
        zona2.pack(fill=tk.X)

        accesos = [
            ("+  Nuevo paciente",    "pac_alta",    C["primario"]),
            ("☰  Ver pacientes",     "pac_listado", C["texto_sub"]),
            ("+  Nueva toma",        "ten_alta",    C["exito"]),
            ("≡  Estudio paciente",  "estudio",     C["advertencia"]),
        ]
        for i, (txt, dest, col) in enumerate(accesos):
            btn = tk.Button(zona2, text=txt, font=(FUENTE, 10),
                            background=col, foreground="white",
                            relief="flat", cursor="hand2", padx=12, pady=10,
                            command=lambda d=dest: navegar(d))
            btn.grid(row=0, column=i, padx=6, sticky="ew")
            zona2.columnconfigure(i, weight=1)

    def _tarjeta(self, parent, titulo, valor, color, col):
        card = tk.Frame(parent, background="white",
                        highlightthickness=1, highlightbackground=C["borde"],
                        padx=20, pady=14)
        card.grid(row=0, column=col, padx=8, pady=4, sticky="ew")
        parent.columnconfigure(col, weight=1)

        tk.Frame(card, height=4, background=color).pack(fill=tk.X)
        tk.Label(card, text=valor, font=(FUENTE, 28, "bold"),
                 background="white", foreground=C["texto"]).pack()
        tk.Label(card, text=titulo, font=(FUENTE, 9),
                 background="white", foreground=C["texto_sub"]).pack()
