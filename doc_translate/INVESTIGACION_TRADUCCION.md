# Investigación técnica para traducir One Must Fall 2097 en DOS

## Archivos comprobados

| Archivo | Observación local |
| --- | --- |
| `ENGLISH.DAT` | 92.784 bytes. Primer desplazamiento en 36.504. La primera entrada se describe como `Help Page 1`. |
| `GERMAN.DAT` | 98.525 bytes. Primer desplazamiento en 35.676. Comparte la descripción de la primera entrada, pero su tabla tiene otra longitud. |
| `GRAPHCHR.DAT` y `CHARSMAL.DAT` | 1.792 y 1.344 bytes respectivamente, coherentes con 224 glifos de 8 y 6 bytes. |
| `SETUP.INI` | Contiene `LANGUAGE="English"`, `LANG="1"` y `LNG="INT"`. Queda por comprobar cómo interviene cada campo en la selección de idioma. |
| `NORTH_AM.TRN`, `KATUSHAI.TRN`, `WAR.TRN` y `WORLD.TRN` | Cuatro recursos locales de torneo. Sus textos se inventariarán junto con los del archivo de idioma. |

La huella SHA-256 del archivo inglés inspeccionado es `42C5F40976C5ABC1D16190B9555336DF282F7DCA2C01C7B2DB2266DEF35EF349`. La presencia de `OMF21.EXE` da una pista sobre la edición. La versión efectiva queda por confirmar dentro del juego.

## Extracción y reconstrucción del archivo de idioma

La documentación de ingeniería inversa describe registros de 36 bytes con un desplazamiento de 32 bits y una descripción de 32 bytes. El tamaño de cada bloque se obtiene restando dos desplazamientos consecutivos. Para recuperar el byte en la posición `i` del bloque se aplica XOR con `(longitud + i) & 0xFF`. La misma operación permite volver a codificarlo. [Formato de los archivos de idioma](https://www.omf2097.com/wiki/doku.php?id=openomf:language)

Una lectura de los binarios locales confirmó que los primeros desplazamientos abarcan 1.014 registros de tabla en inglés y 991 en alemán, incluida la entrada final cuyo desplazamiento coincide con el tamaño de cada archivo. Esas cifras corresponden a posiciones de tabla, no al número de textos visibles. El descifrado de una muestra de la primera entrada inglesa reveló marcas de ancho y centrado. [Volcado de referencia de ENGLISH.DAT](https://www.omf2097.com/wiki/doku.php?id=omf2097:english.dat)

1. Leer la tabla del archivo local en orden y asignar a cada entrada su índice, descripción y rango. Antes de exportar, comprobar los límites y documentar registros vacíos, repetidos o especiales si aparecen.
2. Exportar a un formato editable en UTF-8. Conservar los bytes originales para las cadenas sin cambios y registrar el formato interno de cada bloque, incluidos posibles terminadores, rellenos y saltos de línea.
3. Convertir las traducciones a los bytes esperados por el juego. Si cambia la longitud de un bloque, volver a codificarlo desde su nueva longitud y recalcular los desplazamientos siguientes, incluida la entrada final. Comprobar que una reconstrucción sin traducción produce el mismo archivo.
4. Probar primero con el nombre `ENGLISH.DAT` en una copia, manteniendo la selección inglesa. Así se puede comprobar la carga del contenido antes de investigar si el ejecutable admite un tercer idioma seleccionable.

## Caracteres y comprobación en pantalla

Los archivos de fuente contienen mapas de bits por posición de byte a partir de `0x20`. La fuente grande usa 8 filas por glifo y la pequeña 6. El formato de las fuentes no determina por sí solo la correspondencia con Unicode. Comparar los glifos con el alemán como referencia y probar `áéíóúüñ ÁÉÍÓÚÜÑ ¿¡` en pantallas que utilicen ambas fuentes. Confirmar qué bytes acepta el juego y si alguna rutina altera o reserva ciertos valores. Si faltan glifos, estudiar posiciones disponibles y comprobar que cualquier adaptación represente bien el español sin interferir con los caracteres que el juego ya usa. [Formato de las fuentes](https://www.omf2097.com/wiki/doku.php?id=openomf:font)

El volcado inglés muestra comandos de tamaño, ancho, color y espaciado. Mantener su sintaxis y revisar en DOSBox el ancho en píxeles, el número de líneas y la altura efectiva. Si un valor o nombre se inserta durante el juego, revisar también la variante más larga que se pueda reproducir. [Volcado de referencia de ENGLISH.DAT](https://www.omf2097.com/wiki/doku.php?id=omf2097:english.dat)

## Recursos complementarios

- El editor comunitario de torneos documenta un flujo de compilación de `.TRN` y señala que las partidas `.CHR` incorporan parte de los datos del torneo. Antes de modificar un torneo conviene identificar sus campos de texto y probar guardados nuevos y existentes sobre copias. [Guía de Robyrt para editar torneos](https://www.omf2097.com/wiki/doku.php?id=omf2097:robyrt_tourn)
- Para un texto visible ausente del catálogo, anotar la pantalla y buscar primero en los recursos correspondientes. Los `.BK` y `.PCX` son candidatos para rótulos dibujados. Los ejecutables y los archivos de configuración requieren investigación específica si quedan cadenas sin localizar. [Índice de formatos del juego](https://www.omf2097.com/wiki/doku.php?id=openomf:omf2097_file_formats)
- OpenOMF y el remaster sirven como referencia para identificar pantallas y entender recursos. Sus traducciones tienen formatos propios. El remaster anuncia español, pero la investigación no ha verificado un parche equivalente para esta edición de DOS. [Traducciones de OpenOMF](https://github.com/omf2097/openomf-translations) · [Proyecto OMF-2097-Remastered](https://github.com/Jared-woodruff/OMF-2097-Remastered/)
