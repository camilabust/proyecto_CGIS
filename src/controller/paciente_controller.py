"""
Controlador de Pacientes.
Actúa como intermediario entre la vista y el servicio.
Recibe db por inyección; la vista no toca ni el servicio ni el repo directamente.
"""

from pymongo.database import Database
from servicios import paciente_service as svc


class PacienteController:

    def __init__(self, db: Database):
        self.db = db

    def listar(self):
        ok, msg, datos = svc.obtener_todos(self.db)
        return ok, msg, datos

    def obtener(self, paciente_id: str):
        return svc.obtener_uno(self.db, paciente_id)

    def alta(self, datos: dict):
        return svc.crear(self.db, datos)

    def modificar(self, paciente_id: str, datos: dict):
        return svc.modificar(self.db, paciente_id, datos)

    def baja(self, paciente_id: str):
        return svc.eliminar(self.db, paciente_id)
