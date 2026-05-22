"""
Esquemas de validación para Tensión Arterial.

Estado según valores del atributo 'status' del recurso FHIR Observation:
  registered | preliminary | final | amended | corrected | cancelled |
  entered-in-error | unknown

Campos según LOINC 85354-9 (Blood pressure panel):
  - sistolica        (mmHg)
  - diastolica       (mmHg)
  - metodo           (auscultation, oscillometry, …)
  - sitio_cuerpo     (arm, wrist, …)
  - tamano_brazalete (small, standard, large, …)
  - dispositivo      (esfigmomanómetro, tensiómetro digital, …)
"""

from pydantic import BaseModel, field_validator, model_validator
from typing import Literal, Optional


ESTADOS_FHIR = (
    "registered", "preliminary", "final", "amended",
    "corrected", "cancelled", "entered-in-error", "unknown",
)


def _en_rango(sistolica: int, diastolica: int) -> bool:
    return sistolica < 140 and diastolica < 90


class TensionAlta(BaseModel):
    id_paciente:      str
    sistolica:        int
    diastolica:       int
    metodo:           Optional[str] = None
    sitio_cuerpo:     Optional[str] = None
    tamano_brazalete: Optional[str] = None
    dispositivo:      Optional[str] = None
    estado:           Literal[
                          "registered", "preliminary", "final", "amended",
                          "corrected", "cancelled", "entered-in-error", "unknown"
                      ] = "final"
    fecha:            str                   # DD/MM/AAAA
    descripcion:      Optional[str] = None
    # valor_en_rango se calcula automáticamente; no lo introduce el usuario

    @field_validator("sistolica", "diastolica")
    @classmethod
    def rango_presion(cls, v: int) -> int:
        if not (20 <= v <= 300):
            raise ValueError("Valor de presión fuera de rango fisiológico (20-300 mmHg).")
        return v

    @field_validator("fecha")
    @classmethod
    def fecha_valida(cls, v: str) -> str:
        from datetime import datetime
        try:
            datetime.strptime(v.strip(), "%d/%m/%Y")
        except ValueError:
            raise ValueError("La fecha debe tener formato DD/MM/AAAA.")
        return v.strip()

    @model_validator(mode="after")
    def sis_mayor_que_dia(self) -> "TensionAlta":
        if self.sistolica <= self.diastolica:
            raise ValueError("La sistólica debe ser mayor que la diastólica.")
        return self

    def calcular_en_rango(self) -> bool:
        return _en_rango(self.sistolica, self.diastolica)


class TensionModificar(BaseModel):
    sistolica:        Optional[int] = None
    diastolica:       Optional[int] = None
    metodo:           Optional[str] = None
    sitio_cuerpo:     Optional[str] = None
    tamano_brazalete: Optional[str] = None
    dispositivo:      Optional[str] = None
    estado:           Optional[Literal[
                          "registered", "preliminary", "final", "amended",
                          "corrected", "cancelled", "entered-in-error", "unknown"
                      ]] = None
    fecha:            Optional[str] = None
    descripcion:      Optional[str] = None

    @field_validator("sistolica", "diastolica")
    @classmethod
    def rango_presion(cls, v: Optional[int]) -> Optional[int]:
        if v is not None and not (20 <= v <= 300):
            raise ValueError("Valor de presión fuera de rango fisiológico (20-300 mmHg).")
        return v

    @field_validator("fecha")
    @classmethod
    def fecha_valida(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        from datetime import datetime
        try:
            datetime.strptime(v.strip(), "%d/%m/%Y")
        except ValueError:
            raise ValueError("La fecha debe tener formato DD/MM/AAAA.")
        return v.strip()
