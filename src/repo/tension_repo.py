"""
Repositorio de Tensiones.
Solo acceso a datos. La base de datos llega por inyección.
"""

from bson import ObjectId
from bson.errors import InvalidId
from pymongo.database import Database


COL = "tensiones"


def _id(tension_id: str):
    try:
        return ObjectId(tension_id)
    except InvalidId:
        return None


# ── CRUD ───────────────────────────────────────────────────────────────────────

def insertar(db: Database, datos: dict) -> str:
    resultado = db[COL].insert_one(datos)
    return str(resultado.inserted_id)


def obtener_todas(db: Database) -> list[dict]:
    return [_serializar(d) for d in db[COL].find()]


def obtener_por_id(db: Database, tension_id: str) -> dict | None:
    oid = _id(tension_id)
    if oid is None:
        return None
    doc = db[COL].find_one({"_id": oid})
    return _serializar(doc) if doc else None


def obtener_por_paciente(db: Database, id_paciente: str) -> list[dict]:
    return [_serializar(d) for d in db[COL].find({"id_paciente": id_paciente})]


def actualizar(db: Database, tension_id: str, cambios: dict) -> bool:
    oid = _id(tension_id)
    if oid is None:
        return False
    res = db[COL].update_one({"_id": oid}, {"$set": cambios})
    return res.matched_count > 0


def eliminar(db: Database, tension_id: str) -> bool:
    oid = _id(tension_id)
    if oid is None:
        return False
    res = db[COL].delete_one({"_id": oid})
    return res.deleted_count > 0


# ── Utilidad interna ───────────────────────────────────────────────────────────

def _serializar(doc: dict) -> dict:
    doc["_id"] = str(doc["_id"])

    valores = doc.get("valores", {})

    doc["sistolica"] = valores.get("sistolica", "")
    doc["diastolica"] = valores.get("diastolica", "")
    doc["metodo"] = valores.get("metodo", "")
    doc["sitio_cuerpo"] = valores.get("sitio", valores.get("sitio_cuerpo", ""))
    doc["tamano_brazalete"] = valores.get("brazalete", valores.get("tamano_brazalete", ""))
    doc["dispositivo"] = valores.get("dispositivo", "")

    return doc
