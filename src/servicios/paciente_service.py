"""
Servicio de Pacientes.
Contiene la lógica de negocio: valida con Pydantic y delega el acceso
a datos en el repositorio. Recibe db por inyección de dependencias.
"""

from pydantic import ValidationError
from pymongo.database import Database

from esquemas.paciente_schema import PacienteAlta, PacienteModificar
from repo import paciente_repo as repo


# Resultado estándar: (éxito: bool, mensaje: str, dato opcional)
type Resultado = tuple[bool, str, dict | list | None]


def crear(db: Database, datos: dict) -> Resultado:
    try:
        validado = PacienteAlta(**datos)
    except ValidationError as e:
        return False, _errores(e), None

    id_nuevo = repo.insertar(db, validado.model_dump())
    paciente = repo.obtener_por_id(db, id_nuevo)
    return True, "Paciente registrado correctamente.", paciente


def obtener_todos(db: Database) -> Resultado:
    lista = repo.obtener_todos(db)
    return True, f"{len(lista)} paciente(s) encontrado(s).", lista


def obtener_uno(db: Database, paciente_id: str) -> Resultado:
    p = repo.obtener_por_id(db, paciente_id)
    if p is None:
        return False, "Paciente no encontrado.", None
    return True, "OK", p


def modificar(db: Database, paciente_id: str, datos: dict) -> Resultado:
    try:
        validado = PacienteModificar(**datos)
    except ValidationError as e:
        return False, _errores(e), None

    cambios = {k: v for k, v in validado.model_dump().items() if v is not None}
    if not cambios:
        return False, "No se indicaron campos a modificar.", None

    ok = repo.actualizar(db, paciente_id, cambios)
    if not ok:
        return False, "Paciente no encontrado.", None
    return True, "Paciente actualizado.", repo.obtener_por_id(db, paciente_id)


def eliminar(db: Database, paciente_id: str) -> Resultado:
    ok = repo.eliminar(db, paciente_id)
    if not ok:
        return False, "Paciente no encontrado.", None
    return True, "Paciente eliminado.", None


# ── Utilidad interna ───────────────────────────────────────────────────────────

def _errores(e: ValidationError) -> str:
    return "; ".join(f"{err['loc'][0]}: {err['msg']}" for err in e.errors())
