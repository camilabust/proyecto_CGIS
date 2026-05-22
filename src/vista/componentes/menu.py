import tkinter as tk
from typing import Callable
from vista.componentes.estilos import C, FUENTE

ITEMS = [
    ("inicio",            "⌂",  "Inicio"),
    ("---",               "",   "PACIENTES"),
    ("pac_listado",       "☰",  "Ver pacientes"),
    ("pac_alta",          "+",  "Nuevo paciente"),
    ("---",               "",   "TENSIONES"),
    ("ten_listado",       "♥",  "Ver tensiones"),
    ("ten_alta",          "+",  "Nueva toma"),
    ("---",               "",   "ESTADÍSTICAS"),
    ("estudio",           "≡",  "Estudio paciente"),
]

ANCHO = 200


class MenuLateral:
    def __init__(self, parent: tk.Widget, al_navegar: Callable[[str], None]):
        self.al_navegar = al_navegar
        self._activo: str = "inicio"
        self._botones: dict[str, tk.Frame] = {}

        self.frame = tk.Frame(parent, background=C["menu_bg"], width=ANCHO)
        self.frame.pack_propagate(False)
        self._construir()

    def _construir(self):
        tk.Frame(self.frame, height=12, background=C["menu_bg"]).pack()

        for id_, icono, texto in ITEMS:
            if id_ == "---":
                self._separador(texto)
            else:
                self._boton(id_, icono, texto)

    def _separador(self, texto: str):
        tk.Frame(self.frame, height=1, background="#334155").pack(fill=tk.X, padx=12, pady=4)
        tk.Label(self.frame, text=texto, font=(FUENTE, 7, "bold"),
                 background=C["menu_bg"], foreground="#475569",
                 anchor="w", padx=16).pack(fill=tk.X)

    def _boton(self, id_: str, icono: str, texto: str):
        fila = tk.Frame(self.frame, background=C["menu_bg"], cursor="hand2")
        fila.pack(fill=tk.X, padx=6, pady=1)

        barra = tk.Frame(fila, width=4, background=C["menu_bg"])
        barra.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(fila, text=icono, width=3, font=(FUENTE, 12),
                 background=C["menu_bg"], foreground="#64748B").pack(side=tk.LEFT)
        lbl = tk.Label(fila, text=texto, font=(FUENTE, 9),
                       background=C["menu_bg"], foreground="#94A3B8", anchor="w")
        lbl.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=8)

        fila._barra = barra
        fila._lbl   = lbl
        fila._icono = fila.winfo_children()[1]
        self._botones[id_] = fila

        def _clic(_):
            self.al_navegar(id_)

        for w in (fila, barra, lbl, fila._icono):
            w.bind("<Button-1>", _clic)
            w.bind("<Enter>",    lambda e, f=fila: self._hover(f, True))
            w.bind("<Leave>",    lambda e, f=fila: self._hover(f, False))

    def _hover(self, fila: tk.Frame, entrar: bool):
        if self._activo == self._id_de(fila):
            return
        bg = "#334155" if entrar else C["menu_bg"]
        fila.config(background=bg)
        for w in fila.winfo_children():
            try:
                w.config(background=bg)
            except tk.TclError:
                pass

    def _id_de(self, fila: tk.Frame) -> str:
        for id_, f in self._botones.items():
            if f is fila:
                return id_
        return ""

    def marcar(self, id_: str):
        # Desactivar anterior
        if self._activo in self._botones:
            prev = self._botones[self._activo]
            prev.config(background=C["menu_bg"])
            prev._barra.config(background=C["menu_bg"])
            prev._lbl.config(background=C["menu_bg"], foreground="#94A3B8",
                             font=(FUENTE, 9))
            prev._icono.config(background=C["menu_bg"], foreground="#64748B")

        self._activo = id_
        if id_ in self._botones:
            btn = self._botones[id_]
            btn.config(background=C["menu_activo"])
            btn._barra.config(background=C["acento"])
            btn._lbl.config(background=C["menu_activo"], foreground="white",
                            font=(FUENTE, 9, "bold"))
            btn._icono.config(background=C["menu_activo"], foreground=C["acento"])
