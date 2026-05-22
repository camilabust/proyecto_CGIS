"""
Controlador de Tensiones.
Intermediario entre la vista y el servicio de tensiones.
"""

from pymongo.database import Database
from servicios import tension_service as svc


class TensionController:

    def __init__(self, db: Database):
        self.db = db

    def listar(self):
        return svc.obtener_todas(self.db)

    def obtener(self, tension_id: str):
        return svc.obtener_una(self.db, tension_id)

    def alta(self, datos: dict):
        return svc.crear(self.db, datos)

    def modificar(self, tension_id: str, datos: dict):
        return svc.modificar(self.db, tension_id, datos)

    def baja(self, tension_id: str):
        return svc.eliminar(self.db, tension_id)
    
    def listar_pacientes(self):
        from servicios import paciente_service as pac_svc
        return pac_svc.obtener_todos(self.db)

    def estudio(self, id_paciente: str, ultimas_n: int | None = None):
        return svc.estudio_paciente(self.db, id_paciente, ultimas_n)
