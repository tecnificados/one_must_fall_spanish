"""Exporta e importa el fotograma de ROUND de las arenas DOS."""

import argparse
from functools import lru_cache
from pathlib import Path
from struct import error, iter_unpack, pack, pack_into, unpack_from

from PIL import Image


def leer_arena(datos):
    posiciones = []
    inicio = 9
    while True:
        siguiente, animacion = unpack_from("<IB", datos, inicio)
        posiciones.append(inicio)
        if animacion >= 50:
            break
        if not inicio < siguiente < len(datos):
            raise ValueError("Puntero de animación inválido")
        inicio = siguiente
    if siguiente != inicio:
        raise ValueError("Puntero final de animaciones inválido")

    bloques = [
        (a, b) for a, b in zip(posiciones, posiciones[1:])
        if datos[a + 4] == 6
    ]
    if len(bloques) != 1:
        raise ValueError("Se esperaba un bloque con la animación 6")
    bloque, final = bloques[0]
    cabecera = bloque + 14 + unpack_from("<H", datos, bloque + 12)[0]
    colisiones, cantidad = unpack_from("<HB", datos, cabecera + 8)
    if cantidad != 1:
        raise ValueError("Se esperaba un fotograma en la animación 6")
    texto = cabecera + 11 + 4 * colisiones
    extras = texto + 3 + unpack_from("<H", datos, texto)[0]
    sprite = extras + 1
    for _ in range(datos[extras]):
        sprite += 3 + unpack_from("<H", datos, sprite)[0]

    largo, _, _, ancho, alto, indice, omitido = unpack_from("<HhhHHBB", datos, sprite)
    if indice or omitido or sprite + 12 + largo != final or not (ancho and alto):
        raise ValueError("Estructura de fotograma ROUND no reconocida")

    fondo_ancho, fondo_alto = unpack_from("<HH", datos, 5)
    inicio_paleta = inicio + 6 + fondo_ancho * fondo_alto
    colores = datos[inicio_paleta:inicio_paleta + 768]
    if len(colores) != 768 or max(colores) > 63 or not datos[inicio_paleta - 1]:
        raise ValueError("Paleta de arena inválida")
    paleta = [tuple(v * 255 // 63 for v in colores[i:i + 3]) for i in range(0, 768, 3)]
    return posiciones, sprite, final, (ancho, alto), paleta


def decodificar(datos, ancho, alto):
    pixeles = bytearray(ancho * alto)
    x = y = pos = 0
    while pos < len(datos):
        palabra, = unpack_from("<H", datos, pos)
        pos += 2
        valor, instruccion = divmod(palabra, 4)
        if instruccion == 0:
            x = valor
        elif instruccion == 1:
            if y >= alto or x + valor > ancho or pos + valor > len(datos):
                raise ValueError("Tramo de píxeles fuera del fotograma")
            inicio = y * ancho + x
            pixeles[inicio:inicio + valor] = datos[pos:pos + valor]
            pos += valor
            x = 0
        elif instruccion == 2:
            y = valor
        elif pos == len(datos):
            return bytes(pixeles)
        else:
            break
    raise ValueError("Terminador de fotograma inválido")


def codificar(pixeles, ancho, alto):
    datos = bytearray()
    for y in range(alto):
        fila = pixeles[y * ancho:(y + 1) * ancho]
        x = 0
        while x < ancho:
            inicio = x
            visible = bool(fila[x])
            while x < ancho and bool(fila[x]) == visible:
                x += 1
            if visible:
                datos += pack("<HHH", 4 * y + 2, 4 * inicio, 4 * (x - inicio) + 1)
                datos += fila[inicio:x]
    return bytes(datos + pack("<H", 3))


def importar(imagen, original, paleta):
    # Los colores del rótulo original evitan los índices que la arena
    # remapea durante el combate, como los del fondo del desierto.
    colores_rotulo = sorted(set(original) - {0})
    if not colores_rotulo:
        raise ValueError("El fotograma original no contiene colores visibles")

    @lru_cache(maxsize=4096)
    def indice_cercano(rgb):
        return min(colores_rotulo, key=lambda i: sum(
            (a - b) ** 2 for a, b in zip(rgb, paleta[i])
        ))

    indices = bytearray()
    rgba = iter_unpack("4B", imagen.tobytes())
    for indice, (rojo, verde, azul, alfa) in zip(original, rgba, strict=True):
        color = (rojo, verde, azul)
        if alfa < 128:
            indices.append(0)
        elif indice and paleta[indice] == color:
            indices.append(indice)
        else:
            indices.append(indice_cercano(color))
    return bytes(indices)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcomandos = parser.add_subparsers(dest="accion", required=True)
    for accion in ("exportar", "importar"):
        comando = subcomandos.add_parser(accion)
        comando.add_argument("arena", type=Path)
        comando.add_argument("png", type=Path)
        if accion == "importar":
            comando.add_argument("destino", type=Path)
    args = parser.parse_args()

    try:
        datos = args.arena.read_bytes()
        posiciones, sprite, final, tamano, paleta = leer_arena(datos)
        original = decodificar(datos[sprite + 12:final], *tamano)
        if args.accion == "exportar":
            imagen = Image.new("RGBA", tamano)
            imagen.putdata([(*paleta[i], 255 if i else 0) for i in original])
            with args.png.open("xb") as salida:
                imagen.save(salida, format="PNG")
            return

        with Image.open(args.png, formats=("PNG",)) as png:
            if png.size != tamano:
                raise ValueError(f"El PNG debe medir {tamano[0]} × {tamano[1]} píxeles")
            pixeles = importar(png.convert("RGBA"), original, paleta)

        if pixeles != original:
            fotograma = codificar(pixeles, *tamano)
            diferencia = len(fotograma) - (final - sprite - 12)
            resultado = bytearray(datos[:sprite + 12] + fotograma + datos[final:])
            pack_into("<H", resultado, sprite, len(fotograma))
            for posicion in posiciones:
                siguiente, = unpack_from("<I", datos, posicion)
                nueva_posicion = posicion + diferencia if posicion >= final else posicion
                nuevo_siguiente = siguiente + diferencia if siguiente >= final else siguiente
                pack_into("<I", resultado, nueva_posicion, nuevo_siguiente)
            datos = resultado
        with args.destino.open("xb") as salida:
            salida.write(datos)
    except (OSError, ValueError, IndexError, error) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
