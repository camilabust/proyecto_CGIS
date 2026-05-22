import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from datetime import date
from vista.componentes.formulario import (
    titulo_pagina, seccion, campo, combo,
    boton_primario, boton_secundario, lbl_estado
)
from vista.componentes.estilos import C, FUENTE
from esquemas.tension_schema import ESTADOS_FHIR


class AltaTension:
    def __init__(self, parent: tk.Widget, ctrl_ten, navegar: Callable):
        self.ctrl = ctrl_ten
        self.navegar = navegar
        self.pacientes = []
        self.mapa_pacientes = {}

        self.frame = tk.Frame(parent, background=C["panel"])
        self.frame.pack(fill=tk.BOTH, expand=True, padx=28, pady=20)
        self._construir()

    def _construir(self):
        canvas = tk.Canvas(self.frame, background=C["panel"], highlightthickness=0)
        sb = ttk.Scrollbar(self.frame, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        inner = tk.Frame(canvas, background=C["panel"])
        win = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _resize(e):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.itemconfig(win, width=e.width)

        canvas.bind("<Configure>", _resize)

        p = inner
        titulo_pagina(p, "Nueva Toma de Tensión")
        ttk.Separator(p).pack(fill=tk.X, pady=8)

        seccion(p, "Identificación")
        self.v_paciente = self._combo_pacientes(p)

        seccion(p, "Valores LOINC 85354-9")
        self.v_sis = campo(p, "Sistólica (mmHg)", requerido=True)
        self.v_dia = campo(p, "Diastólica (mmHg)", requerido=True)
        self.v_metodo = campo(p, "Método")
        self.v_sitio = campo(p, "Sitio del cuerpo")
        self.v_brazo = campo(p, "Tamaño brazalete")
        self.v_disp = campo(p, "Dispositivo")

        seccion(p, "Seguimiento")
        self.v_estado = combo(p, "Estado FHIR", list(ESTADOS_FHIR), requerido=True)
        self.v_estado.set("final")

        hoy = date.today().strftime("%d/%m/%Y")
        self.v_fecha = campo(p, "Fecha (DD/MM/AAAA)", requerido=True)
        self.v_fecha.set(hoy)

        self.v_desc = campo(p, "Descripción")

        ttk.Separator(p).pack(fill=tk.X, pady=10)

        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X)

        boton_primario(zona, "✔ Guardar", self._guardar).pack(side=tk.LEFT)
        boton_secundario(
            zona,
            "✕ Cancelar",
            lambda: self.navegar("ten_listado")
        ).pack(side=tk.LEFT, padx=8)

        self.lbl = lbl_estado(zona)
        self.lbl.pack(side=tk.LEFT, padx=12)

    def _combo_pacientes(self, parent):
        fila = tk.Frame(parent, background=C["panel"])
        fila.pack(fill=tk.X, pady=5)

        tk.Label(
            fila,
            text="Paciente *",
            width=24,
            anchor="e",
            background=C["panel"],
            foreground=C["texto"],
            font=(FUENTE, 10)
        ).pack(side=tk.LEFT, padx=(0, 12))

        var = tk.StringVar()
        cb = ttk.Combobox(fila, textvariable=var, state="readonly", width=45)

        ok, msg, pacientes = self.ctrl.listar_pacientes()
        if ok:
            opciones = []
            for p in pacientes:
                nombre = p.get("nombre", "")
                apellidos = p.get("apellidos", "")
                pid = p.get("_id", "")
                texto = f"{nombre} {apellidos} — {pid[:8]}..."
                opciones.append(texto)
                self.mapa_pacientes[texto] = pid

            cb["values"] = opciones
            if opciones:
                cb.current(0)

        cb.pack(side=tk.LEFT, fill=tk.X, expand=True)
        return var

    def _guardar(self):
        paciente_txt = self.v_paciente.get()

        if not paciente_txt:
            self.lbl.config(
                text="✗ Debes seleccionar un paciente.",
                foreground=C["peligro"]
            )
            return

        try:
            sis = int(self.v_sis.get().strip())
            dia = int(self.v_dia.get().strip())
        except ValueError:
            self.lbl.config(
                text="✗ Sistólica y Diastólica deben ser números enteros.",
                foreground=C["peligro"]
            )
            return

        datos = {
            "id_paciente": self.mapa_pacientes[paciente_txt],
            "sistolica": sis,
            "diastolica": dia,
            "metodo": self.v_metodo.get().strip() or None,
            "sitio_cuerpo": self.v_sitio.get().strip() or None,
            "tamano_brazalete": self.v_brazo.get().strip() or None,
            "dispositivo": self.v_disp.get().strip() or None,
            "estado": self.v_estado.get(),
            "fecha": self.v_fecha.get().strip(),
            "descripcion": self.v_desc.get().strip() or None,
        }

        ok, msg, _ = self.ctrl.alta(datos)

        if ok:
            messagebox.showinfo("Registrado", msg)
            self.navegar("ten_listado")
        else:
            self.lbl.config(text=f"✗ {msg}", foreground=C["peligro"])