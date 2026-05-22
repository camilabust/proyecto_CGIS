import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable
from vista.componentes.formulario import (
    seccion, campo, combo, boton_primario, boton_secundario, lbl_estado
)
from vista.componentes.estilos import C, FUENTE
from esquemas.tension_schema import ESTADOS_FHIR


class ModificarTension:
    def __init__(self, parent: tk.Widget, ctrl_ten, tension: dict,
                 al_guardar: Callable):
        self.ctrl      = ctrl_ten
        self.tension   = tension
        self.al_guardar = al_guardar

        self.frame = tk.Frame(parent, background=C["panel"], padx=24, pady=20)
        self.frame.pack(fill=tk.BOTH, expand=True)
        self._construir()

    def _construir(self):
        p  = self.frame
        t  = self.tension

        tk.Label(p, text="Modificar Toma de Tensión",
                 font=(FUENTE, 14, "bold"),
                 background=C["panel"], foreground=C["primario"]).pack(anchor="w")
        ttk.Separator(p).pack(fill=tk.X, pady=10)

        seccion(p, "Valores LOINC 85354-9")
        self.v_sis    = campo(p, "Sistólica (mmHg)")
        self.v_dia    = campo(p, "Diastólica (mmHg)")
        self.v_metodo = campo(p, "Método")
        self.v_sitio  = campo(p, "Sitio del cuerpo")
        self.v_brazo  = campo(p, "Tamaño brazalete")
        self.v_disp   = campo(p, "Dispositivo")

        seccion(p, "Seguimiento")
        self.v_estado = combo(p, "Estado FHIR", list(ESTADOS_FHIR))
        self.v_fecha  = campo(p, "Fecha (DD/MM/AAAA)")
        self.v_desc   = campo(p, "Descripción")

        # Prerellenar
        self.v_sis.set(str(t.get("sistolica", "")))
        self.v_dia.set(str(t.get("diastolica", "")))
        self.v_metodo.set(t.get("metodo", "") or "")
        self.v_sitio.set(t.get("sitio_cuerpo", "") or "")
        self.v_brazo.set(t.get("tamano_brazalete", "") or "")
        self.v_disp.set(t.get("dispositivo", "") or "")
        self.v_estado.set(t.get("estado", "final"))
        self.v_fecha.set(t.get("fecha", ""))
        self.v_desc.set(t.get("descripcion", "") or "")

        ttk.Separator(p).pack(fill=tk.X, pady=10)
        zona = tk.Frame(p, background=C["panel"])
        zona.pack(fill=tk.X)
        boton_primario(zona, "✔ Guardar", self._guardar).pack(side=tk.LEFT)
        boton_secundario(zona, "✕ Cancelar", self.al_guardar).pack(side=tk.LEFT, padx=8)
        self.lbl = lbl_estado(zona)
        self.lbl.pack(side=tk.LEFT, padx=12)

    def _guardar(self):
        datos: dict = {}
        try:
            if self.v_sis.get().strip():
                datos["sistolica"] = int(self.v_sis.get().strip())
            if self.v_dia.get().strip():
                datos["diastolica"] = int(self.v_dia.get().strip())
        except ValueError:
            self.lbl.config(text="✗ Las presiones deben ser números enteros.",
                            foreground=C["peligro"])
            return

        for key, var in [
            ("metodo", self.v_metodo),
            ("sitio_cuerpo", self.v_sitio),
            ("tamano_brazalete", self.v_brazo),
            ("dispositivo", self.v_disp),
            ("estado", self.v_estado),
            ("fecha", self.v_fecha),
            ("descripcion", self.v_desc),
        ]:
            val = var.get().strip()
            if val:
                datos[key] = val

        ok, msg, _ = self.ctrl.modificar(self.tension["_id"], datos)
        if ok:
            messagebox.showinfo("Actualizado", msg)
            self.al_guardar()
        else:
            self.lbl.config(text=f"✗ {msg}", foreground=C["peligro"])
