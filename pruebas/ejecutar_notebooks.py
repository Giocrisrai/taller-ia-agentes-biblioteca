"""Ejecuta los notebooks de principio a fin, sin llave de Groq (modo simulado).

Es lo que vive un estudiante que todavía no tiene su llave. Si una celda falla, el
script termina con error y dice cuál.

    pip install nbclient ipykernel langchain langchain-classic langchain-groq groq python-dotenv
    python pruebas/ejecutar_notebooks.py
"""

import os
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

CARPETA = Path(__file__).resolve().parent.parent / "notebooks"


def main() -> int:
    os.environ.pop("GROQ_API_KEY", None)
    fallas = 0
    archivos = sorted(CARPETA.glob("*.ipynb"))
    for archivo in archivos:
        inicio = time.time()
        notebook = nbformat.read(archivo, as_version=4)
        try:
            NotebookClient(notebook, timeout=120, kernel_name="python3").execute(cwd=str(CARPETA))
            print(f"OK    {archivo.name} ({time.time() - inicio:.0f} s)")
        except CellExecutionError as error:
            fallas += 1
            print(f"FALLA {archivo.name}\n{str(error)[-1500:]}")
    return 1 if fallas or not archivos else 0


if __name__ == "__main__":
    sys.exit(main())
