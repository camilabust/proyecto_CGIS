# AppSanitaria

Sistema de escritorio para la gestión de pacientes y tomas de tensión arterial en un centro sanitario.

Desarrollado en **Python + Tkinter + PyMongo**, con arquitectura de 3 capas y patrón MVC en la presentación.

---

## Estructura del proyecto

```
src/
├── main.py                        # Punto de entrada
├── dependencias/
│   └── db.py                      # Conexión MongoDB (inyección de dependencias)
├── esquemas/
│   ├── paciente_schema.py         # Validación Pydantic — Paciente
│   └── tension_schema.py          # Validación Pydantic — Tensión (FHIR + LOINC)
├── repo/
│   ├── paciente_repo.py           # Acceso a MongoDB — Pacientes
│   └── tension_repo.py            # Acceso a MongoDB — Tensiones
├── servicios/
│   ├── paciente_service.py        # Lógica de negocio — Pacientes
│   └── tension_service.py         # Lógica de negocio + estudio estadístico
├── controller/
│   ├── paciente_controller.py     # Intermediario vista ↔ servicio
│   └── tension_controller.py
└── vista/
    ├── raiz.py                    # Ventana principal + navegación
    ├── estudio.py                 # Pantalla de estudio estadístico
    ├── componentes/
    │   ├── estilos.py             # Paleta de colores y ttk.Style
    │   ├── cabecera.py
    │   ├── menu.py                # Menú lateral
    │   ├── tabla.py               # Treeview reutilizable
    │   ├── formulario.py          # Helpers de formulario (DRY)
    │   └── dashboard.py
    ├── pacientes/
    │   ├── listado.py
    │   ├── alta.py
    │   ├── modificar.py
    │   └── baja.py
    └── tensiones/
        ├── listado.py
        ├── alta.py
        ├── modificar.py
        └── baja.py
```

---

## Requisitos previos

- Python 3.12+
- MongoDB 6.0+ corriendo en `localhost:27017`

---

## Instalación y ejecución

```bash
# 1. Clonar o descomprimir el proyecto
cd proyecto_appsanitaria

# 2. Crear entorno virtual
python -m venv .venv

# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Iniciar MongoDB
#    - Con MongoDB Community: asegúrate de que el servicio esté activo
#    - Con MongoDB Compass: conecta a mongodb://localhost:27017
#    - Con Docker:
#      docker run -d -p 27017:27017 mongo:7

# 5. Ejecutar la aplicación
python src/main.py
```

La base de datos `sanitaria` y las colecciones `pacientes` / `tensiones` se crean automáticamente al insertar el primer documento.

---

## Funcionalidades (Apartado E1)

### Pacientes
- CRUD completo: alta, consulta, modificación, baja
- Validación: nombre, apellidos, género FHIR (`male | female | other | unknown`), fecha DD/MM/AAAA

### Tensiones arteriales
- CRUD completo
- Campos según **LOINC 85354-9**: sistólica, diastólica, método, sitio corporal, tamaño de brazalete, dispositivo
- Estado según **FHIR Observation**: `registered | preliminary | final | amended | corrected | cancelled | entered-in-error | unknown`
- `valor_en_rango` calculado automáticamente: `true` si sistólica < 140 y diastólica < 90

### Estudio estadístico
- Media de sistólica y diastólica
- Última toma registrada
- Total de tomas
- Filtro opcional de las últimas N tomas

---

## Arquitectura

| Capa | Archivos | Responsabilidad |
|---|---|---|
| Presentación | `vista/` | Interfaz Tkinter — solo UI |
| Negocio | `servicios/` | Validación Pydantic + lógica |
| Datos | `repo/` | Acceso a MongoDB — solo CRUD |
| Dependencias | `dependencias/db.py` | Ciclo de vida de la conexión |

Los controladores (`controller/`) actúan como intermediarios entre vista y servicios. La base de datos se inyecta desde `main.py` hacia abajo, sin que ninguna capa inferior la instancie directamente.

---

## Tecnologías

- **Python 3.12**
- **Tkinter** — interfaz gráfica
- **PyMongo 4.7** — cliente MongoDB
- **Pydantic v2** — validación de datos
- **MongoDB 6+** — base de datos
