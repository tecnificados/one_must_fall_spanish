# One Must Fall 2097 en español de España

Proyecto de traducción al castellano del juego original de DOS. El primer objetivo es traducir todos los textos extraídos de `ENGLISH.DAT` y entregarlos en lotes jugables. Los textos propios de los torneos y de otros recursos se incorporarán conforme se localicen.

## Cómo probar lo que hay

En Windows, abre [run_translate.bat](run_translate.bat) y elige **Regular Game** si aparece el selector de arranque. El lanzador usa DOSBox Staging 0.83.0 y ejecuta `OMF.EXE` desde `prueba_translate/`. En el menú principal del lote de prueba deben aparecer **UN JUGADOR**, **CONFIGURACIÓN**, **AYUDA**, **CLASIFICACIÓN** y **SALIR**.

El lote actual incluye el menú **CONFIGURACIÓN**, la selección de controles, el teclado personalizado y las opciones de vídeo. También permite revisar **OPCIONES DE JUEGO → OPCIONES AVANZADAS**, las biografías y atributos de **UN JUGADOR → ELIGE PILOTO**, la selección de robot, la pausa con Esc, los avisos y bonificaciones de combate y **CLASIFICACIÓN**. El [plan de traducción](doc_translate/PLAN_TRADUCCION.md#primer-lote-de-la-fase-2) detalla las comprobaciones pendientes.

En un combate de varios asaltos, **ASALTO** aparece antes de **FIGHT**. El usuario comprobó el rótulo en las cinco arenas tras corregir su paleta.

Abre **AYUDA** desde ese menú. La primera página incluye temporalmente la misma línea de caracteres españoles bajo el título y al final, una en cada tamaño de letra. El usuario confirmó que se puede avanzar a la segunda página, que sigue en inglés hasta el lote de ayuda.

El usuario ha confirmado que los rótulos acentuados del menú se ven bien tras el ajuste de la línea base. En la ayuda, los caracteres son legibles en ambos tamaños y el trazo de las tildes se ve sobre las letras, aunque cuesta distinguir su forma.

La raíz contiene la instalación original y sirve de referencia. Los cambios de traducción se aplican en `prueba_translate/`. Esa carpeta es una copia de juego completa y el emulador puede escribir allí la configuración y las partidas.

## Cambiar de idioma en la copia de prueba

Cierra DOSBox y ejecuta [restore.bat](restore.bat) para reponer los recursos originales, o [backToTheTranslation.bat](backToTheTranslation.bat) para regenerar el castellano desde el catálogo con Python 3. Abre de nuevo [run_translate.bat](run_translate.bat). El último botón del menú debe mostrar **QUIT** en inglés o **SALIR** en castellano.

Los dos BAT gestionan el idioma y las fuentes. Para restaurar **ROUND**, copia los cinco archivos `ARENA0.BK` a `ARENA4.BK` de la raíz a `prueba_translate/` con DOSBox cerrado. Para volver a aplicar **ASALTO**, usa el conversor con el PNG editado.

Si la compilación falla, el BAT mantiene la ventana abierta y muestra el error. Si aparece un error de escritura, comprueba que DOSBox esté cerrado antes de volver a intentarlo.

## Archivos del proyecto

| Archivo | Contenido |
| --- | --- |
| [Plan de traducción](doc_translate/PLAN_TRADUCCION.md) | Fases, alcance, criterios de revisión y estado de la prueba técnica. |
| [Investigación técnica](doc_translate/INVESTIGACION_TRADUCCION.md) | Formato binario de los textos, fuentes, torneos y referencias consultadas. |
| [Tabla de progreso](doc_translate/PROGRESO_TRADUCCION.csv) | Estado, comprobaciones y tareas pendientes de las ocho fases. |
| [Inventario de textos](doc_translate/INVENTARIO_TEXTOS.csv) | Pantallas, rutas, recursos e índices del catálogo. Incluye la comprobación en DOSBox y los casos pendientes. |
| [Catálogo de traducciones](doc_translate/TRADUCCIONES.csv) | Entradas de `ENGLISH.DAT` con el inglés en la primera columna y el castellano en la segunda. |
| [Script de prueba](doc_translate/prueba_menu.py) | Lee y reconstruye el archivo de idioma, prepara una copia de la instalación y modifica el rótulo del menú. |
| [Compilador del catálogo](doc_translate/compilar_traduccion.py) | Lee el CSV y genera el archivo de idioma y las dos fuentes de la copia de prueba. |
| [Conversor de ASALTO](doc_translate/convertir_asalto.py) | Exporta e importa el fotograma de la animación 6 de cada arena. [Procedimiento](doc_translate/INVESTIGACION_TRADUCCION.md#rótulos-gráficos-de-combate). |
| [Lanzador de prueba](run_translate.bat) | Abre la copia de trabajo en DOSBox Staging. |
| [Restauración de la copia](restore.bat) | Repone el idioma y las fuentes originales en `prueba_translate/` y verifica cada archivo byte a byte. |
| [Volver a la traducción](backToTheTranslation.bat) | Compila de nuevo el idioma castellano y sus fuentes desde el catálogo con Python 3. |

## Estado actual

- El archivo raíz `ENGLISH.DAT` se reconstruyó byte a byte antes de generar la variante. Su SHA-256 es `42C5F40976C5ABC1D16190B9555336DF282F7DCA2C01C7B2DB2266DEF35EF349`.
- La variante inicial de «SALIR» tenía SHA-256 `DC3DA5DDD1FDC55B68D751838748D61548F1ED9A1BF914477A262F44064CB7B6`. El lote actual conserva la primera página de ayuda de prueba, el menú principal y los glifos de ambas fuentes, e incorpora los textos de la fase 2 compilados hasta hoy.
- La instalación de referencia es la versión 2.1 para DOS, descargada de [DOS Games](https://dosgames.com/game/one-must-fall-2097) según el usuario. Se ha comprobado el repertorio español de prueba en las dos fuentes.
- Las fases 0 y 1 están cerradas. El usuario comprobó el menú y la ayuda traducidos y confirmó que, tras restaurar los archivos originales, el juego volvió a mostrar «QUIT». El catálogo contiene 1.013 entradas, incluidas 15 vacías.
- La fase 2 está en curso. El catálogo tiene 203 celdas en castellano, 11 del lote técnico y 192 de la fase 2. Una captura confirmó el título y los atributos del selector. Después se compilaron las diez biografías y el texto auxiliar del jefe. La fase 4 cubre los diálogos previos al combate, las noticias y los finales.

## Cómo editar el catálogo

Abre el CSV como UTF-8 y selecciona el punto y coma como separador. Conserva el orden de las filas y edita la columna **Castellano**. Una celda vacía indica que se usará la entrada original al preparar un lote. Mantén las marcas de formato, los parámetros y los saltos de línea de cada entrada. Consulta la [representación de los bloques](doc_translate/INVESTIGACION_TRADUCCION.md#representación-de-los-bloques-en-el-csv) antes de editar caracteres especiales.

El catálogo cubre `ENGLISH.DAT`. Los textos propios de torneos y otros recursos quedan por inventariar. Con DOSBox cerrado, ejecuta `python -B doc_translate/compilar_traduccion.py` desde la raíz para regenerar el idioma y las fuentes de la copia.

Si hace falta reconstruir la prueba desde cero, ejecuta `python doc_translate/prueba_menu.py` desde la raíz. El script espera que `prueba_translate/` no exista y se detiene si ya está creada. Para conservar las partidas y los ajustes de una copia anterior, archívala antes de regenerar.

## Traducción y revisión en pantalla

1. Para cerrar la fase 2 quedan los rótulos gráficos de inicio de combate, victoria y derrota, el separador de miles de la puntuación y la revisión del recorrido de un combate hasta la pantalla de resultados. El usuario ya verificó Configuración, incluidas las opciones de vídeo y la asignación de teclas.
2. Codex traduce los textos extraídos por lotes, mantiene el glosario y entrega cada versión jugable con las pantallas que han cambiado y cómo llegar a ellas.
3. El usuario revisa los textos en DOSBox y comunica la pantalla y el texto visible si detecta cortes, traducciones que necesitan ajuste o inglés residual. Codex corrige el catálogo, regenera la versión y registra el resultado.
