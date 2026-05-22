"""
Vista del Estudio de Tensiones por paciente.
Muestra media sistólica/diastólica, última toma y número total.
Permite filtrar las últimas N tomas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from vista.componentes.formulario import titulo_pagina, boton_primario
from vista.componentes.tabla import Tabla
from vista.componentes.estilos import C, FUENTE


COLS_TOMAS = [
    {"id": "fecha",          "titulo": "Fecha",      "ancho": 120, "stretch": False},
    {"id": "sistolica",      "titulo": "Sistólica",  "ancho": 90,  "stretch": False},
    {"id": "diastolica",     "titulo": "Diastólica", "ancho": 90,  "stretch": False},
    {"id": "valor_en_rango", "titulo": "En rango",   "ancho": 90,  "stretch": False},
    {"id": "estado",         "titulo": "Estado",     "ancho": 100, "stretch": False},
    {"id": "descripcion",    "titulo": "Descripción","ancho": 220},
]


class EstudioTensiones:
    def __init__(self, parent: tk.Widget, ctrl_ten):
        self.ctrl = ctrl_ten

        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=28, pady=20)

        self._construir()

    def _construir(self):
        p = self.frame

        titulo_pagina(p, "Estudio de Tensiones")
        ttk.Separator(p).pack(fill=tk.X, pady=8)

        # =========================
        # Zona búsqueda
        # =========================

        zona_bus = tk.Frame(p, background=C["panel"])
        zona_bus.pack(fill=tk.X, pady=10)

        tk.Label(
            zona_bus,
            text="Paciente:",
            font=(FUENTE, 10),
            background=C["panel"],
            foreground=C["texto"]
        ).pack(side=tk.LEFT)

        pacientes = self.ctrl.db["pacientes"].find()

        self.mapa_pacientes = {}
        nombres = []

        for pac in pacientes:
            nombre = f"{pac.get('nombre', '')} {pac.get('apellidos', '')}".strip()

            self.mapa_pacientes[nombre] = str(pac["_id"])
            nombres.append(nombre)

        self.combo_paciente = ttk.Combobox(
            zona_bus,
            values=nombres,
            state="readonly",
            width=35
        )

        self.combo_paciente.pack(side=tk.LEFT, padx=10)

        tk.Label(
            zona_bus,
            text="Últimas N tomas:",
            font=(FUENTE, 10),
            background=C["panel"],
            foreground=C["texto"]
        ).pack(side=tk.LEFT, padx=(20, 5))

        self.v_n = tk.StringVar()

        ttk.Entry(
            zona_bus,
            textvariable=self.v_n,
            width=6
        ).pack(side=tk.LEFT)

        boton_primario(
            zona_bus,
            "Calcular",
            self._calcular
        ).pack(side=tk.LEFT, padx=12)

        ttk.Separator(p).pack(fill=tk.X, pady=10)

        # =========================
        # Resumen
        # =========================

        self.zona_res = tk.Frame(p, background=C["panel"])
        self.zona_res.pack(fill=tk.X, pady=8)

        # =========================
        # Tabla
        # =========================

        self.tabla = Tabla(p, COLS_TOMAS, altura=14)
        self.tabla.frame.pack(fill=tk.BOTH, expand=True)

    def _calcular(self):

        nombre = self.combo_paciente.get()

        if not nombre:
            messagebox.showwarning(
                "Atención",
                "Selecciona un paciente."
            )
            return

        id_pac = self.mapa_pacientes.get(nombre)

        n_str = self.v_n.get().strip()

        ultimas_n = None

        if n_str:
            try:
                ultimas_n = int(n_str)

                if ultimas_n <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Error",
                    "El valor de N debe ser un entero positivo."
                )
                return

        ok, msg, resultado = self.ctrl.estudio(id_pac, ultimas_n)

        if not ok:
            messagebox.showerror("Sin datos", msg)
            return

        # =========================
        # Limpiar resumen previo
        # =========================

        for w in self.zona_res.winfo_children():
            w.destroy()

        datos = [
            ("Total tomas", str(resultado["total"])),
            ("Media sistólica", f"{resultado['media_sistolica']} mmHg"),
            ("Media diastólica", f"{resultado['media_diastolica']} mmHg"),
            ("Última fecha", resultado["ultima_toma"].get("fecha", "-")),
        ]

        for etq, val in datos:

            card = tk.Frame(
                self.zona_res,
                background="white",
                bd=1,
                relief="solid"
            )

            card.pack(side=tk.LEFT, padx=10, pady=4)

            tk.Label(
                card,
                text=etq,
                font=(FUENTE, 9),
                background="white",
                foreground=C["texto_sub"]
            ).pack(padx=18, pady=(10, 2))

            tk.Label(
                card,
                text=val,
                font=(FUENTE, 15, "bold"),
                background="white",
                foreground=C["primario"]
            ).pack(padx=18, pady=(0, 10))

        # =========================
        # Tabla
        # =========================

        tomas = resultado["tomas"]

        for t in tomas:
            t["valor_en_rango"] = "✔ Sí" if t.get("valor_en_rango") else "✘ No"

        self.tabla.cargar(tomas)