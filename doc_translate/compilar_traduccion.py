"""Compila el catálogo y prepara las fuentes de la copia de pruebas."""

import csv
import re
from pathlib import Path

from prueba_menu import COPIA, RAIZ, leer, reconstruir


CATALOGO = Path(__file__).with_name("TRADUCCIONES.csv")
CARACTERES = "áéíóúüñÁÉÍÓÚÜÑ¿¡"
CODIGOS = {caracter: 0xE0 + indice for indice, caracter in enumerate(CARACTERES)}
ESCAPE = re.compile(r"\\(?:\\|x7F)")


def representar(bloque):
    return bloque.decode("ascii").replace("\\", r"\\").replace("\x7f", r"\x7F")


def codificar(texto):
    resultado = bytearray()
    posicion = 0
    while posicion < len(texto):
        caracter = texto[posicion]
        if caracter == "\\":
            escape = ESCAPE.match(texto, posicion)
            if escape is None:
                raise ValueError(f"Secuencia de escape desconocida en posición {posicion}")
            resultado.append(127 if escape[0] == r"\x7F" else 92)
            posicion = escape.end()
            continue
        if caracter in CODIGOS:
            resultado.append(CODIGOS[caracter])
        elif caracter == "\n" or 32 <= ord(caracter) <= 126:
            resultado.append(ord(caracter))
        else:
            raise ValueError(f"Carácter sin glifo asignado: {caracter!r}")
        posicion += 1
    return bytes(resultado)


def preparar_fuente(original, alto):
    fuente = bytearray(original)
    if len(fuente) != 224 * alto:
        raise ValueError("Tamaño inesperado de la fuente")

    def glifo(caracter):
        inicio = (ord(caracter) - 32) * alto
        return original[inicio:inicio + alto]

    for caracter, base in zip(CARACTERES, "aeiouunAEIOUUN?!", strict=True):
        filas = glifo(base)
        if caracter in "¿¡":
            filas = filas[::-1]
        else:
            primera = next(indice for indice, fila in enumerate(filas) if fila)
            ultima = max(indice for indice, fila in enumerate(filas) if fila)
            if base == "i" and alto == 8:
                # La tilde sustituye al punto del glifo original.
                primera = 2
            cuerpo = list(filas[primera:ultima + 1])
            acento = 0x24 if caracter in "üÜ" else 0x34 if caracter in "ñÑ" else 0x18
            if primera == 0:
                # Haz sitio arriba manteniendo la última fila en la línea base.
                repetida = next(
                    indice for indice in range(len(cuerpo) - 1)
                    if cuerpo[indice] == cuerpo[indice + 1]
                )
                cuerpo.pop(repetida)
                primera = 1
            filas = (
                bytes(primera - 1)
                + bytes([acento, *cuerpo])
                + bytes(alto - ultima - 1)
            )
        inicio = (CODIGOS[caracter] - 32) * alto
        fuente[inicio:inicio + alto] = filas
    return bytes(fuente)


def compilar(original):
    descripciones, textos = leer(original)
    if reconstruir(descripciones, textos) != original:
        raise ValueError("La reconstrucción del original difiere del archivo de partida")
    with CATALOGO.open(encoding="utf-8-sig", newline="") as archivo:
        filas = csv.reader(archivo, delimiter=";", strict=True)
        if next(filas, None) != ["Inglés", "Castellano"]:
            raise ValueError("El CSV debe tener las columnas Inglés y Castellano")
        traducciones = []
        for indice, (fila, bloque) in enumerate(zip(filas, textos, strict=True)):
            try:
                ingles, castellano = fila
                if ingles != representar(bloque):
                    raise ValueError("El texto inglés difiere del original")
                traducciones.append(codificar(castellano) if castellano else bloque)
            except ValueError as error:
                raise ValueError(f"Entrada {indice}: {error}") from error
    resultado = reconstruir(descripciones, traducciones)
    if leer(resultado) != (descripciones, traducciones):
        raise ValueError("La reconstrucción no conserva las entradas esperadas")
    return resultado


def main():
    if not (COPIA / "OMF.EXE").is_file():
        raise SystemExit("Falta la instalación de prueba en prueba_translate/")
    recursos = {
        nombre: preparar_fuente((RAIZ / nombre).read_bytes(), alto)
        for nombre, alto in (("GRAPHCHR.DAT", 8), ("CHARSMAL.DAT", 6))
    }
    recursos["ENGLISH.DAT"] = compilar((RAIZ / "ENGLISH.DAT").read_bytes())
    for nombre, contenido in recursos.items():
        destino = COPIA / nombre
        provisional = destino.with_suffix(".traduccion.tmp")
        try:
            provisional.write_bytes(contenido)
            provisional.replace(destino)
        except PermissionError as error:
            raise SystemExit(f"No se pudo escribir {destino.name}: {error}") from None
        finally:
            provisional.unlink(missing_ok=True)
    print("Lote compilado en", COPIA)


if __name__ == "__main__":
    main()
