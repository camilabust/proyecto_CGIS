"""
Capa de dependencias: gestión del ciclo de vida de la conexión MongoDB.
Se expone get_db() para inyectar la base de datos en los repositorios.
"""

from pymongo import MongoClient
from pymongo.database import Database

_cliente: MongoClient | None = None
_bd: Database | None = None

MONGO_URI   = "mongodb://localhost:27017"
NOMBRE_BD   = "sanitaria"


def conectar() -> None:
    global _cliente, _bd
    _cliente = MongoClient(MONGO_URI, serverSelectionTimeoutMS=4000)
    _cliente.admin.command("ping")          # falla rápido si no hay servidor
    _bd = _cliente[NOMBRE_BD]


def get_db() -> Database:
    if _bd is None:
        raise RuntimeError("Base de datos no inicializada. Llama a conectar() primero.")
    return _bd


def cerrar() -> None:
    global _cliente, _bd
    if _cliente:
        _cliente.close()
    _cliente = None
    _bd = None
