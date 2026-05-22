"""
Servicio de Tensiones.
Lógica de negocio: validación, cálculo de valor_en_rango y estudio estadístico.
"""

from pydantic import ValidationError
from pymongo.database import Database

from esquemas.tension_schema import TensionAlta, TensionModificar
from repo import tension_repo as repo
from repo import paciente_repo as paciente_repo


type Resultado = tuple[bool, str, dict | list | None]


# ── CRUD ───────────────────────────────────────────────────────────────────────

def crear(db: Database, datos: dict) -> Resultado:
    try:
        validado = TensionAlta(**datos)
    except ValidationError as e:
        return False, _errores(e), None

    # Verificar que el paciente existe
    if paciente_repo.obtener_por_id(db, validado.id_paciente) is None:
        return False, "El paciente indicado no existe.", None

    doc = validado.model_dump()
    doc["valor_en_rango"] = validado.calcular_en_rango()

    id_nuevo = repo.insertar(db, doc)
    tension = repo.obtener_por_id(db, id_nuevo)
    return True, "Toma registrada correctamente.", tension


def obtener_todas(db: Database) -> Resultado:
    lista = repo.obtener_todas(db)
    return True, f"{len(lista)} toma(s) encontrada(s).", lista


def obtener_una(db: Database, tension_id: str) -> Resultado:
    t = repo.obtener_por_id(db, tension_id)
    if t is None:
        return False, "Toma no encontrada.", None
    return True, "OK", t


def modificar(db: Database, tension_id: str, datos: dict) -> Resultado:
    try:
        validado = TensionModificar(**datos)
    except ValidationError as e:
        return False, _errores(e), None

    cambios = {k: v for k, v in validado.model_dump().items() if v is not None}
    if not cambios:
        return False, "No se indicaron campos a modificar.", None

    # Recalcular valor_en_rango si cambian las presiones
    tension_actual = repo.obtener_por_id(db, tension_id)
    if tension_actual:
        sis = cambios.get("sistolica", tension_actual["sistolica"])
        dia = cambios.get("diastolica", tension_actual["diastolica"])
        cambios["valor_en_rango"] = sis < 140 and dia < 90

    ok = repo.actualizar(db, tension_id, cambios)
    if not ok:
        return False, "Toma no encontrada.", None
    return True, "Toma actualizada.", repo.obtener_por_id(db, tension_id)


def eliminar(db: Database, tension_id: str) -> Resultado:
    ok = repo.eliminar(db, tension_id)
    if not ok:
        return False, "Toma no encontrada.", None
    return True, "Toma eliminada.", None


# ── Estudio estadístico ────────────────────────────────────────────────────────

def estudio_paciente(db: Database, id_paciente: str, ultimas_n: int | None = None) -> Resultado:
    """
    Devuelve un dict con:
      - total: número total de tomas
      - media_sistolica
      - media_diastolica
      - ultima_toma: dict de la toma más reciente (por fecha)
      - tomas: lista de tomas (todas o las últimas n)
    """
    tomas = repo.obtener_por_paciente(db, id_paciente)

    if not tomas:
        return False, "El paciente no tiene tomas registradas.", None

    # Ordenar por fecha DD/MM/AAAA para encontrar la última
    from datetime import datetime

    def _parse(t: dict):
        try:
            return datetime.strptime(t.get("fecha", "01/01/1900"), "%d/%m/%Y")
        except ValueError:
            return datetime.min

    tomas_ord = sorted(tomas, key=_parse, reverse=True)

    media_sis = round(sum(t["sistolica"] for t in tomas) / len(tomas), 1)
    media_dia = round(sum(t["diastolica"] for t in tomas) / len(tomas), 1)

    muestra = tomas_ord[:ultimas_n] if ultimas_n else tomas_ord

    resultado = {
        "total":           len(tomas),
        "media_sistolica": media_sis,
        "media_diastolica": media_dia,
        "ultima_toma":     tomas_ord[0],
        "tomas":           muestra,
    }
    return True, "Estudio generado.", resultado


# ── Utilidad interna ───────────────────────────────────────────────────────────

def _errores(e: ValidationError) -> str:
    return "; ".join(f"{err['loc'][0]}: {err['msg']}" for err in e.errors())
