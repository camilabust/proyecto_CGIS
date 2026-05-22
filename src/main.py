"""
AppSanitaria — punto de entrada.

Responsabilidades:
  1. Conectar con MongoDB (dependencias/db.py)
  2. Crear la ventana Tkinter
  3. Pasar la base de datos a la capa de presentación por inyección
  4. Gestionar el cierre limpio

El resto de la lógica (negocio, datos, interfaz) está en sus capas correspondientes.
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Añadir src/ al path para que los imports funcionen desde cualquier CWD
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dependencias.db import conectar, get_db, cerrar
from vista.raiz import VentanaPrincipal


def main() -> None:
    # 1. Conexión a MongoDB
    try:
        conectar()
    except Exception as e:
        root_tmp = tk.Tk()
        root_tmp.withdraw()
        messagebox.showerror(
            "Error de conexión",
            f"No se pudo conectar a MongoDB.\n\n{e}\n\n"
            "Verifica que el servicio esté activo en mongodb://localhost:27017"
        )
        root_tmp.destroy()
        sys.exit(1)

    # 2. Ventana principal
    root = tk.Tk()
    root.withdraw()                         # ocultar hasta tener el layout listo

    db = get_db()
    app = VentanaPrincipal(root, db)        # inyección de la BD

    # Centrar en pantalla
    root.update_idletasks()
    w, h = root.winfo_width(), root.winfo_height()
    x = (root.winfo_screenwidth()  - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"+{x}+{y}")
    root.deiconify()

    # 3. Cierre limpio
    def al_cerrar():
        cerrar()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", al_cerrar)
    root.mainloop()


if __name__ == "__main__":
    main()
