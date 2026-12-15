"""Descarga contratos del SECOP II desde datos.gov.co y los guarda en un CSV."""

import csv
import os
import sys
from pathlib import Path

import requests

URL_API = "https://www.datos.gov.co/resource/jbjy-vk9h.json"
LIMITE = 100
TIMEOUT_SEGUNDOS = 30
ARCHIVO_SALIDA = Path("data") / "contratos_secop.csv"


def construir_encabezados() -> dict:
    """Devuelve los encabezados HTTP, con el App Token si existe en el entorno."""
    encabezados = {}
    token = os.getenv("SOCRATA_APP_TOKEN")
    if token:
        encabezados["X-App-Token"] = token
    return encabezados


def descargar_registros() -> list[dict]:
    """Consulta la API y devuelve la lista de registros; termina el programa si hay error."""
    try:
        respuesta = requests.get(
            URL_API,
            params={"$limit": LIMITE},
            headers=construir_encabezados(),
            timeout=TIMEOUT_SEGUNDOS,
        )
    except requests.exceptions.Timeout:
        sys.exit(f"Error: la API no respondió en {TIMEOUT_SEGUNDOS} segundos.")
    except requests.exceptions.ConnectionError as error:
        sys.exit(f"Error de conexión: no se pudo contactar la API ({error}).")
    except requests.exceptions.RequestException as error:
        sys.exit(f"Error inesperado en la solicitud: {error}")

    if respuesta.status_code != 200:
        sys.exit(
            f"Error HTTP {respuesta.status_code} al consultar la API: "
            f"{respuesta.text[:300]}"
        )

    try:
        return respuesta.json()
    except ValueError as error:
        sys.exit(f"Error: la respuesta no es un JSON válido ({error}).")


def obtener_columnas(registros: list[dict]) -> list[str]:
    """Reúne todas las columnas presentes en cualquier registro, en orden de aparición."""
    columnas = {}
    for registro in registros:
        for clave in registro:
            columnas.setdefault(clave, None)
    return list(columnas)


def guardar_csv(registros: list[dict], columnas: list[str], ruta: Path) -> None:
    """Guarda los registros en un CSV utf-8-sig; las columnas faltantes quedan vacías."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    try:
        with ruta.open("w", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=columnas, restval="")
            escritor.writeheader()
            escritor.writerows(registros)
    except OSError as error:
        sys.exit(f"Error al escribir el archivo {ruta}: {error}")


def main() -> None:
    """Descarga los contratos, los guarda en CSV e imprime un resumen."""
    registros = descargar_registros()
    columnas = obtener_columnas(registros)
    guardar_csv(registros, columnas, ARCHIVO_SALIDA)
    print(f"Se guardaron {len(registros)} registros en {ARCHIVO_SALIDA}.")
    print(f"El archivo tiene {len(columnas)} columnas.")


if __name__ == "__main__":
    main()
