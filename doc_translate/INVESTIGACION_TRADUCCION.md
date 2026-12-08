# Investigación técnica para traducir One Must Fall 2097 en DOS

## Archivos comprobados

| Archivo | Observación local |
| --- | --- |
| `ENGLISH.DAT` | 92.784 bytes. Primer desplazamiento en 36.504. La primera entrada se describe como `Help Page 1`. |
| `GERMAN.DAT` | 98.525 bytes. Primer desplazamiento en 35.676. Comparte la descripción de la primera entrada, pero su tabla tiene otra longitud. |
| `GRAPHCHR.DAT` y `CHARSMAL.DAT` | 1.792 y 1.344 bytes respectivamente, coherentes con 224 glifos de 8 y 6 bytes. |
| `SETUP.INI` | Contiene `LANGUAGE="English"`, `LANG="1"` y `LNG="INT"`. Queda por comprobar cómo interviene cada campo en la selección de idioma. |
| `NORTH_AM.TRN`, `KATUSHAI.TRN`, `WAR.TRN` y `WORLD.TRN` | Cuatro recursos locales de torneo. Sus textos se inventariarán junto con los del archivo de idioma. |

La huella SHA-256 del archivo inglés inspeccionado es `42C5F40976C5ABC1D16190B9555336DF282F7DCA2C01C7B2DB2266DEF35EF349`. El usuario identifica la instalación como la versión 2.1 para DOS y señala [DOS Games](https://dosgames.com/game/one-must-fall-2097) como origen de la descarga. La instalación contiene `OMF21.EXE`.

## Extracción y reconstrucción del archivo de idioma

La documentación de ingeniería inversa describe registros de 36 bytes con un desplazamiento de 32 bits y una descripción de 32 bytes. El tamaño de cada bloque se obtiene restando dos desplazamientos consecutivos. Para recuperar el byte en la posición `i` del bloque se aplica XOR con `(longitud + i) & 0xFF`. La misma operación permite volver a codificarlo. [Formato de los archivos de idioma](https://www.omf2097.com/wiki/doku.php?id=openomf:language)

Una lectura de los binarios locales confirmó que los primeros desplazamientos abarcan 1.014 registros de tabla en inglés y 991 en alemán, incluida la entrada final cuyo desplazamiento coincide con el tamaño de cada archivo. Esas cifras corresponden a posiciones de tabla, no al número de textos visibles. El descifrado de una muestra de la primera entrada inglesa reveló marcas de ancho y centrado. [Volcado de referencia de ENGLISH.DAT](https://www.omf2097.com/wiki/doku.php?id=omf2097:english.dat)

1. Leer la tabla del archivo local en orden y asignar a cada entrada su índice, descripción y rango. Antes de exportar, comprobar los límites y documentar registros vacíos, repetidos o especiales si aparecen.
2. Exportar a un formato editable en UTF-8. Conservar los bytes originales para las cadenas sin cambios y registrar el formato interno de cada bloque, incluidos posibles terminadores, rellenos y saltos de línea.
3. Convertir las traducciones a los bytes esperados por el juego. Si cambia la longitud de un bloque, volver a codificarlo desde su nueva longitud y recalcular los desplazamientos siguientes, incluida la entrada final. Comprobar que una reconstrucción sin traducción produce el mismo archivo.
4. Probar primero con el nombre `ENGLISH.DAT` en una copia, manteniendo la selección inglesa. Así se puede comprobar la carga del contenido antes de investigar si el ejecutable admite un tercer idioma seleccionable.

## Representación de los bloques en el CSV

El [catálogo](TRADUCCIONES.csv) usa UTF-8 con BOM, punto y coma como separador y campos entre comillas. Exporta los 1.013 bloques de `ENGLISH.DAT` en orden, incluidos 15 bloques vacíos. La primera fila de datos corresponde al índice 0. El registro terminal de la tabla de desplazamientos carece de bloque de texto.

Los saltos de línea se conservan dentro de las celdas. El byte `0x7F` se representa como `\x7F` y la barra inversa literal como `\\`. El catálogo conserva los sufijos presentes en el recurso. Por ejemplo, la entrada 257 pasa de `QUITa` a `SALIRa`, con su salto de línea final. DOSBox muestra «SALIR».

## Caracteres y comprobación en pantalla

El primer lote de prueba asigna `0xE0` a `0xEF` a los caracteres `áéíóúüñÁÉÍÓÚÜÑ¿¡`, en ese orden. El compilador genera ambos archivos de fuente a partir de los originales y sustituye solo esos glifos en la copia de prueba. El usuario comprobó el repertorio en ambos tamaños en la ayuda de DOSBox. Los caracteres son legibles y las tildes se ven sobre las letras, aunque cuesta distinguir su forma.

Los archivos de fuente contienen mapas de bits por posición de byte a partir de `0x20`. La fuente grande usa 8 filas por glifo y la pequeña 6. Al generar caracteres con tilde, diéresis o virgulilla, el compilador conserva la fila inferior del glifo base. El usuario confirmó en el menú que el ajuste corrigió el desplazamiento de las letras acentuadas. [Formato de las fuentes](https://www.omf2097.com/wiki/doku.php?id=openomf:font)

El volcado inglés muestra comandos de tamaño, ancho, color y espaciado. Mantener su sintaxis y revisar en DOSBox el ancho en píxeles, el número de líneas y la altura efectiva. Si un valor o nombre se inserta durante el juego, revisar también la variante más larga que se pueda reproducir. [Volcado de referencia de ENGLISH.DAT](https://www.omf2097.com/wiki/doku.php?id=omf2097:english.dat)

## Restauración y recompilación

[restore.bat](../restore.bat) copia `ENGLISH.DAT`, `GRAPHCHR.DAT` y `CHARSMAL.DAT` desde la raíz a `prueba_translate/` y compara cada destino byte a byte. El usuario verificó que el menú volvió a mostrar «QUIT». [backToTheTranslation.bat](../backToTheTranslation.bat) ejecuta el compilador con Python 3. Se comprobó que la recompilación reprodujo los tres recursos traducidos y que la entrada 257 volvió a contener `SALIRa`.

El lote de la fase 2 ocupa 91.909 bytes y se verificó que el resultado de compilar el catálogo coincide byte a byte con `prueba_translate/ENGLISH.DAT`. Las biografías del selector están en las entradas 135 a 144 y se ajustaron a un máximo estimado de cinco líneas a partir de la captura de Crystal. La entrada 145 es un texto auxiliar del jefe. En la pantalla VS., la captura de Crystal contra Christian permitió identificar los parlamentos 752 y 903.

Huellas SHA-256 de los recursos de la copia de prueba con el lote actual.

| Archivo en `prueba_translate/` | SHA-256 |
| --- | --- |
| `ENGLISH.DAT` | `DFB8DE60345383D551A147CADDF143D94B13A7E6BB69FD2EDEDAAE5B58CF4B39` |
| `GRAPHCHR.DAT` | `EB71FE2751C4C6C83C207A7811D039A28E20AACC06883A315035A1D567592473` |
| `CHARSMAL.DAT` | `C5091EA0CB3218704E596701BE6650C73CEB6571B0FDA14B35C1FBD614ACE4BC` |

## Rótulos gráficos de combate

Los archivos originales `ARENA0.BK` a `ARENA4.BK` contienen los mismos bloques de animación 6 a 11. Se comprobó recorriendo la tabla de offsets y comparando los bloques byte a byte tras excluir el puntero al bloque siguiente. OpenOMF identifica el 6 como Round, el 7 como número de asalto, el 8 como You lose, el 9 como You win, el 10 como FIGHT y el 11 como READY para combates a un solo asalto. Queda verificar en DOSBox la aparición de You lose y READY. [Formato BK](https://www.omf2097.com/wiki/doku.php?id=openomf:bk) · [Código de arena de OpenOMF](https://raw.githubusercontent.com/omf2097/openomf/master/src/game/scenes/arena.c)

La animación 6 contiene un fotograma de 112 × 28 píxeles. El usuario editó el PNG de **ASALTO** y verificó el resultado en DOSBox en las cinco arenas. La primera importación podía escoger índices de color reservados a la arena, incluido el intervalo `0x60–0x9F` que cambia en el desierto. El conversor limita ahora la importación a los índices visibles del fotograma original. Mantiene sus dimensiones, la posición y la temporización, y actualiza los punteros posteriores cuando cambia el tamaño de los datos. Se verificó la ida y vuelta sin edición byte a byte en las cinco arenas y se comprobó que la edición afecta únicamente al fotograma 6 y a los punteros necesarios. [Paletas de OMF](https://www.omf2097.com/wiki/doku.php?id=openomf:palettes)

Desde la raíz, instala Pillow y exporta el fotograma original si necesitas volver a editarlo.

```powershell
python -m pip install Pillow
python doc_translate/convertir_asalto.py exportar ARENA0.BK ROUND.png
```

Guarda el PNG editado como `ASALTO.png`, con transparencia y las mismas dimensiones. Genera los cinco archivos con nombres de salida nuevos. El conversor exige rutas de salida que no existan.

```powershell
foreach ($arena in 0..4) {
    python doc_translate/convertir_asalto.py importar "ARENA$arena.BK" ASALTO.png "ARENA$arena-ASALTO.BK"
    if ($LASTEXITCODE -ne 0) { break }
}
```

Con DOSBox cerrado, instala cada archivo generado en `prueba_translate/` con el nombre original de la arena. Los BAT gestionan el idioma y las fuentes. Si quieres restaurar **ROUND**, repón los cinco `ARENA*.BK` desde la raíz en la copia de prueba.

Las entradas 201 a 206 de `ENGLISH.DAT` contienen los rótulos de avisos y bonificaciones. Queda identificar el código que convierte el valor numérico de los puntos en texto con comas.

## Recursos complementarios

- El editor comunitario de torneos documenta un flujo de compilación de `.TRN` y señala que las partidas `.CHR` incorporan parte de los datos del torneo. Antes de modificar un torneo conviene identificar sus campos de texto y probar guardados nuevos y existentes sobre copias. [Guía de Robyrt para editar torneos](https://www.omf2097.com/wiki/doku.php?id=omf2097:robyrt_tourn)
- Para un texto visible ausente del catálogo, anotar la pantalla y buscar primero en los recursos correspondientes. Los `.BK` y `.PCX` son candidatos para rótulos dibujados. Los ejecutables y los archivos de configuración requieren investigación específica si quedan cadenas sin localizar. [Índice de formatos del juego](https://www.omf2097.com/wiki/doku.php?id=openomf:omf2097_file_formats)
- OpenOMF y el remaster sirven como referencia para identificar pantallas y entender recursos. Sus traducciones tienen formatos propios. El remaster anuncia español, pero la investigación no ha verificado un parche equivalente para esta edición de DOS. [Traducciones de OpenOMF](https://github.com/omf2097/openomf-translations) · [Proyecto OMF-2097-Remastered](https://github.com/Jared-woodruff/OMF-2097-Remastered/)
