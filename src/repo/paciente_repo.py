"""
Repositorio de Pacientes.
Solo acceso a datos: sin lógica de negocio, sin validación Pydantic.
Recibe la base de datos por inyección (db: Database).
"""

from bson import ObjectId
from bson.errors import InvalidId
from pymongo.database import Database


COL = "pacientes"


def _id(paciente_id: str):
    try:
        return ObjectId(paciente_id)
    except InvalidId:
        return None


# ── CRUD ───────────────────────────────────────────────────────────────────────

def insertar(db: Database, datos: dict) -> str:
    resultado = db[COL].insert_one(datos)
    return str(resultado.inserted_id)


def obtener_todos(db: Database) -> list[dict]:
    docs = db[COL].find()
    return [_serializar(d) for d in docs]


def obtener_por_id(db: Database, paciente_id: str) -> dict | None:
    oid = _id(paciente_id)
    if oid is None:
        return None
    doc = db[COL].find_one({"_id": oid})
    return _serializar(doc) if doc else None


def actualizar(db: Database, paciente_id: str, cambios: dict) -> bool:
    oid = _id(paciente_id)
    if oid is None:
        return False
    res = db[COL].update_one({"_id": oid}, {"$set": cambios})
    return res.matched_count > 0


def eliminar(db: Database, paciente_id: str) -> bool:
    oid = _id(paciente_id)
    if oid is None:
        return False
    res = db[COL].delete_one({"_id": oid})
    return res.deleted_count > 0


# ── Utilidad interna ───────────────────────────────────────────────────────────

def _serializar(doc: dict) -> dict:
    doc["_id"] = str(doc["_id"])
    return doc
