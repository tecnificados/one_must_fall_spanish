# One Must Fall 2097 en español de España

Proyecto de traducción por fases del juego original de DOS. La instalación de esta carpeta ya funciona en DOSBox Staging. El objetivo es traducir la interfaz, la ayuda, los textos de combate, la narrativa y los torneos, con una prueba en el juego al cerrar cada lote.

## Cómo probar lo que hay

En Windows, abre [run_translate.bat](run_translate.bat). El lanzador usa el DOSBox Staging portable 0.83.0 del árbol `retro_script` y ejecuta `OMF.EXE` desde `prueba_translate/`. En el menú principal, la última opción debe mostrar **SALIR**. Se ha confirmado en pantalla.

La raíz contiene la instalación original y sirve de referencia. Los cambios de traducción se aplican en `prueba_translate/`. Esa carpeta es una copia de juego completa y el emulador puede escribir allí la configuración y las partidas.

## Archivos del proyecto

| Archivo | Contenido |
| --- | --- |
| [Plan de traducción](doc_translate/PLAN_TRADUCCION.md) | Fases, alcance, criterios de revisión y estado de la prueba técnica. |
| [Investigación técnica](doc_translate/INVESTIGACION_TRADUCCION.md) | Formato binario de los textos, fuentes, torneos y referencias consultadas. |
| [Script de prueba](doc_translate/prueba_menu.py) | Lee y reconstruye el archivo de idioma, prepara una copia de la instalación y modifica el rótulo del menú. |
| [Lanzador de prueba](run_translate.bat) | Abre la copia de trabajo en DOSBox Staging. |

## Estado al cerrar la sesión

- El archivo raíz `ENGLISH.DAT` se reconstruyó byte a byte antes de generar la variante. Su SHA-256 es `42C5F40976C5ABC1D16190B9555336DF282F7DCA2C01C7B2DB2266DEF35EF349`.
- La variante cambia solo el texto de la entrada 257, de `QUIT` a `SALIR`, y conserva los bytes finales de la cadena. Su SHA-256 es `DC3DA5DDD1FDC55B68D751838748D61548F1ED9A1BF914477A262F44064CB7B6`.
- La versión exacta del juego y el repertorio de caracteres que admite cada fuente quedan por comprobar.

Si hace falta reconstruir la prueba desde cero, ejecuta `python doc_translate/prueba_menu.py` desde la raíz. El script espera que `prueba_translate/` no exista y se detiene si ya está creada. Para conservar las partidas y los ajustes de una copia anterior, archívala antes de regenerar.

## Cómo continuar

1. Mantener «SALIR» como comprobación de referencia y preparar una variante con una página de ayuda corta. Conservar las marcas de formato y revisar los saltos, el ancho y la altura en DOSBox.
2. Probar `áéíóúüñ ÁÉÍÓÚÜÑ ¿¡` en pantallas que usen la fuente grande y la pequeña. Anotar qué byte y glifo corresponde a cada carácter antes de traducir lotes completos.
3. Cerrar DOSBox y verificar la restauración en la copia. Guardar el archivo de prueba, colocar en su sitio una copia del `ENGLISH.DAT` original y comprobar su huella y que el menú vuelve a mostrar «QUIT». Después se puede reponer la variante.
4. Registrar el resultado, confirmar la versión del juego si aparece en pantalla y empezar el primer lote de menús, opciones y mensajes de combate según el plan.
