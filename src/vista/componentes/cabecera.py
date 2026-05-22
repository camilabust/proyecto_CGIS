import tkinter as tk
from datetime import datetime
from vista.componentes.estilos import C, FUENTE


class Cabecera:
    def __init__(self, parent: tk.Widget):
        self.frame = tk.Frame(parent, background=C["cabecera_bg"], height=55)
        self.frame.pack_propagate(False)
        self._construir()

    def _construir(self):
        # Cruz médica
        tk.Label(self.frame, text=" ✚ ", font=(FUENTE, 18, "bold"),
                 background=C["acento"], foreground="white",
                 padx=4).pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(self.frame, text="  AppSanitaria",
                 font=(FUENTE, 14, "bold"),
                 background=C["cabecera_bg"], foreground="white").pack(side=tk.LEFT)

        tk.Label(self.frame, text="Sistema de Gestión Sanitaria",
                 font=(FUENTE, 9),
                 background=C["cabecera_bg"], foreground="#94A3B8").pack(side=tk.LEFT, padx=10)

        # Reloj
        self.lbl_hora = tk.Label(self.frame, text="",
                                  font=(FUENTE, 9),
                                  background=C["cabecera_bg"],
                                  foreground="#94A3B8", padx=16)
        self.lbl_hora.pack(side=tk.RIGHT)
        self._tick()

    def _tick(self):
        self.lbl_hora.config(text=datetime.now().strftime("%d/%m/%Y  %H:%M:%S"))
        self.lbl_hora.after(1000, self._tick)
