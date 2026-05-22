"""
Ventana raíz de la aplicación.
Gestiona el layout (cabecera + menú + contenido) y la navegación entre vistas.
Los controladores se construyen aquí y se pasan a las vistas por inyección.
"""

import tkinter as tk
from pymongo.database import Database

from vista.componentes.estilos import C, aplicar_estilos
from vista.componentes.cabecera import Cabecera
from vista.componentes.menu import MenuLateral


class VentanaPrincipal:
    def __init__(self, root: tk.Tk, db: Database):
        self.root = root
        self.db   = db

        # Construir controladores una sola vez y pasarlos a las vistas
        from controller.paciente_controller import PacienteController
        from controller.tension_controller  import TensionController
        self.ctrl_pac = PacienteController(db)
        self.ctrl_ten = TensionController(db)

        self._configurar_ventana()
        aplicar_estilos(root)
        self._construir_layout()
        self._navegar("inicio")

    # ── Configuración ──────────────────────────────────────────────────────────

    def _configurar_ventana(self):
        self.root.title("AppSanitaria")
        self.root.geometry("1200x720")
        self.root.minsize(800, 550)
        self.root.configure(background=C["fondo"])

    # ── Layout ─────────────────────────────────────────────────────────────────

    def _construir_layout(self):
        # Cabecera superior
        Cabecera(self.root).frame.pack(side=tk.TOP, fill=tk.X)

        # Cuerpo: menú + contenido
        cuerpo = tk.Frame(self.root, background=C["fondo"])
        cuerpo.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.menu = MenuLateral(cuerpo, al_navegar=self._navegar)
        self.menu.frame.pack(side=tk.LEFT, fill=tk.Y)

        tk.Frame(cuerpo, width=1, background=C["borde"]).pack(side=tk.LEFT, fill=tk.Y)

        self.contenido = tk.Frame(cuerpo, background=C["panel"])
        self.contenido.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # ── Navegación ─────────────────────────────────────────────────────────────

    def _limpiar(self):
        for w in self.contenido.winfo_children():
            w.destroy()

    def _navegar(self, destino: str):
        self._limpiar()
        self.menu.marcar(destino)

        if destino == "inicio":
            from vista.componentes.dashboard import Dashboard
            Dashboard(self.contenido, self.ctrl_pac, self.ctrl_ten, self._navegar)

        elif destino == "pac_listado":
            from vista.pacientes.listado import ListadoPacientes
            ListadoPacientes(self.contenido, self.ctrl_pac, self._navegar)

        elif destino == "pac_alta":
            from vista.pacientes.alta import AltaPaciente
            AltaPaciente(self.contenido, self.ctrl_pac, self._navegar)

        elif destino == "ten_listado":
            from vista.tensiones.listado import ListadoTensiones
            ListadoTensiones(self.contenido, self.ctrl_ten, self._navegar)

        elif destino == "ten_alta":
            from vista.tensiones.alta import AltaTension
            AltaTension(self.contenido, self.ctrl_ten, self._navegar)

        elif destino == "estudio":
            from vista.estudio import EstudioTensiones
            EstudioTensiones(self.contenido, self.ctrl_ten)
