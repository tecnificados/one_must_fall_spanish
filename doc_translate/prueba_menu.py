"""Prepara una copia de OMF con un único cambio en el menú principal."""

from pathlib import Path
from shutil import copy2
from struct import Struct


REGISTRO = Struct("<I32s")
RAIZ = Path(__file__).resolve().parents[1]
COPIA = RAIZ / "prueba_translate"


def xor_bloque(bloque):
    return bytes(valor ^ ((len(bloque) + indice) & 255)
                 for indice, valor in enumerate(bloque))


def leer(datos):
    inicio = int.from_bytes(datos[:4], "little")
    tabla = list(REGISTRO.iter_unpack(datos[:inicio]))
    offsets = [offset for offset, _ in tabla]
    if offsets[0] != inicio or offsets[-1] != len(datos) or offsets != sorted(offsets):
        raise ValueError("Tabla de idioma incompatible con esta prueba")
    textos = [xor_bloque(datos[a:b]) for a, b in zip(offsets, offsets[1:])]
    return [descripcion for _, descripcion in tabla], textos


def reconstruir(descripciones, textos):
    offset = len(descripciones) * REGISTRO.size
    tabla = bytearray()
    contenido = bytearray()
    for descripcion, texto in zip(descripciones[:-1], textos, strict=True):
        tabla.extend(REGISTRO.pack(offset, descripcion))
        contenido.extend(xor_bloque(texto))
        offset += len(texto)
    tabla.extend(REGISTRO.pack(offset, descripciones[-1]))
    return bytes(tabla + contenido)


def main():
    original = (RAIZ / "ENGLISH.DAT").read_bytes()
    descripciones, textos = leer(original)
    if reconstruir(descripciones, textos) != original or textos[257] != b"QUITa\n":
        raise ValueError("El archivo no coincide con el formato o el rótulo esperado")
    textos[257] = b"SALIRa\n"
    traducido = reconstruir(descripciones, textos)
    if leer(traducido) != (descripciones, textos):
        raise ValueError("La reconstrucción no conserva las entradas esperadas")

    COPIA.mkdir()
    for archivo in RAIZ.iterdir():
        if archivo.is_file() and not archivo.name.startswith("."):
            copy2(archivo, COPIA / archivo.name)
    (COPIA / "ENGLISH.DAT").write_bytes(traducido)
    print("Reconstrucción idéntica verificada. Entrada 257: QUIT → SALIR.")
    print(COPIA)


if __name__ == "__main__":
    main()
