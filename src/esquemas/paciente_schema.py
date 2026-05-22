from pydantic import BaseModel, Field, field_validator
from datetime import datetime, date

GENEROS = {
    "male",
    "female",
    "other"
}


class PacienteBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50)
    apellidos: str = Field(..., min_length=2, max_length=80)
    genero: str
    fecha_nacimiento: str

    @field_validator("genero")
    @classmethod
    def validar_genero(cls, v):
        if v not in GENEROS:
            raise ValueError("Género no válido")
        return v

    @field_validator("fecha_nacimiento")
    @classmethod
    def validar_fecha(cls, v):
        try:
            fecha = datetime.strptime(v, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError("Formato de fecha inválido (DD/MM/AAAA)")

        if fecha > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")

        return v


class PacienteAlta(PacienteBase):
    pass


class PacienteModificar(PacienteBase):
    pass