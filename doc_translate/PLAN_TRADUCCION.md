# Plan de traducción de One Must Fall 2097

El objetivo es jugar al original de DOS en español de España. La primera pasada cubre todos los textos extraídos de `ENGLISH.DAT`, con entregas jugables por lotes para que el usuario pueda empezar a revisarlos mientras avanza la traducción. Los textos propios de los torneos y de otros recursos se incorporan conforme se localicen. La [investigación técnica](INVESTIGACION_TRADUCCION.md) recoge las comprobaciones sobre los archivos.

## Fases

| Fase | Trabajo y entregable | Criterio de cierre |
| --- | --- | --- |
| 0. Preparación | Identificar la versión y el origen de la instalación, registrar las huellas de los archivos, preparar una copia de trabajo y hacer un inventario por recurso y pantalla. | La copia arranca en DOSBox y hay un mapa inicial de los textos, con los de origen incierto marcados para investigar. |
| 1. Prueba técnica | Compilar el catálogo CSV en un `ENGLISH.DAT` de prueba. Preparar una variante con menús y una página corta de ayuda para probar el formato y los caracteres españoles en las dos fuentes. | Una reconstrucción sin cambios coincide byte a byte. El usuario comprueba la variante en pantalla y se verifica la restauración del original en la copia. Queda registrada la correspondencia entre caracteres, bytes y glifos. |
| 2. Interfaz y combate | Traducir menús, opciones, selección de piloto y robot, biografías del selector, mensajes de combate, rótulos dibujados en sprites como «Round», «FIGHT» y «You win», resultados y marcadores visibles. Fijar el glosario con este primer lote. | Se recorren los menús y se juega una partida hasta los resultados. Se revisan cortes, alineación, indicadores, valores variables y los rótulos al inicio del asalto y al anunciar el resultado. |
| 3. Ayuda y controles | Traducir la ayuda integrada, instrucciones, movimientos y consejos. | Se revisan todas las páginas en pantalla, con sus saltos de línea, formato y referencias a teclas. |
| 4. Arcade y narrativa | Traducir los diálogos, las noticias y los finales que aparezcan durante el modo arcade. | Se comprueban las variantes accesibles y se registra cómo activar cada escena. Las que queden sin reproducir figuran como pendientes. |
| 5. Torneos | Traducir selección, taller, mejoras, avisos, descripciones, diálogos y desenlaces de los cuatro torneos. Revisar qué cadenas proceden de los `.TRN`. | Se verifica el flujo de inscripción, combate y guardado y carga en cada torneo, con partidas nuevas y partidas previas de prueba cuando proceda. |
| 6. Textos restantes | Rastrear el inglés que quede visible. Inventariar por separado la configuración externa, el multijugador en red, los manuales y el texto dibujado en imágenes. Acordar qué utilidades y documentación se incorporan. | Cada texto residual queda localizado y resuelto o registrado con su alcance y motivo. |
| 7. Prueba final y entrega | Generar el paquete para la edición validada, con instrucciones de instalación y restauración, lista de archivos y registro de cobertura. | Se instala sobre una copia limpia y se repiten las rutas principales en DOSBox. Se verifican las huellas de los archivos restaurados. |

## Seguimiento

La [tabla de progreso](PROGRESO_TRADUCCION.csv) recoge el estado de las fases 0 a 7. Las fases 0 y 1 están cerradas, la fase 2 está en curso y las fases 3 a 7 están pendientes.

La instalación de referencia es la versión 2.1 para DOS, descargada de [DOS Games](https://dosgames.com/game/one-must-fall-2097) según el usuario. El [inventario inicial](INVENTARIO_TEXTOS.csv) recoge las rutas, los recursos y los índices de búsqueda. Se observaron el selector de arranque, el logotipo inicial y el menú principal. El menú principal se cotejó con las entradas 248 a 257 y mostró «SALIR» al arrancar `FILE0001.EXE nosetup` desde la copia de prueba. La revisión de opciones, ayuda, partida hasta resultados y selección y taller de torneos se hará con los lotes que incluyan sus textos.

Codex traduce el catálogo, prepara cada versión jugable y documenta las pantallas modificadas y su ruta de acceso. El usuario comprueba los textos en DOSBox e indica la pantalla y el texto visible cuando encuentre una incidencia. Codex localiza la entrada, corrige el catálogo, regenera el lote y actualiza la tabla con lo comprobado y lo pendiente.

## Estado de la prueba técnica

- Reconstrucción sin cambios de `ENGLISH.DAT` verificada byte a byte.
- Arranque de `prueba_translate` mediante `run_translate.bat` confirmado por el usuario en DOSBox Staging. El menú principal muestra «SALIR» en lugar de «QUIT».
- El primer lote generado desde el CSV incluye el menú principal y la primera página de ayuda. El usuario confirmó en DOSBox que los rótulos acentuados del menú se ven bien tras corregir su alineación. La captura de la primera página de ayuda mostró que el texto cabe en el marco.
- El usuario confirmó que los caracteres españoles se leen en ambos tamaños en la ayuda corregida. El trazo de las tildes es visible sobre las letras, aunque cuesta distinguir su forma.
- El usuario confirmó que la ayuda avanza a la segunda página. Esa página sigue en inglés y se traducirá en el lote de ayuda.
- El usuario confirmó que [restore.bat](../restore.bat) devolvió el juego al inglés y que «QUIT» volvió a aparecer en pantalla. El primer intento de volver al castellano dejó un archivo temporal de la fuente grande y el idioma seguía en inglés. Al repetir [backToTheTranslation.bat](../backToTheTranslation.bat) con DOSBox cerrado se verificaron los tres recursos generados y la entrada «SALIR». El BAT deja visible el error si falla la compilación.

## Primer lote de la fase 2

El lote añadió 91 traducciones a la copia de prueba. La captura del selector confirmó los títulos y atributos en castellano y mostró la biografía de Crystal en inglés. La actualización incorpora las diez biografías del selector y el texto auxiliar del jefe. La compilación verificó la reconstrucción del archivo de idioma. El usuario confirmó en DOSBox que se leen bien las diez biografías del selector.

La [captura del selector](../capturas_translate/Captura%20de%20pantalla%202026-12-06%20181732.png) sirvió para estimar cinco líneas por biografía. La [captura de Crystal contra Christian](../capturas_translate/Captura%20de%20pantalla%202026-12-06%20182145.png) permitió cotejar las entradas 752 y 903 del diálogo previo al combate. Su traducción corresponde a la fase 4.

- **OPCIONES DE JUEGO.** La captura del 7 de diciembre mostró recortes en velocidad, modo de combate y potencia. Se acortaron a «RITMO», «MODO» y «DAÑO 1/2». El usuario confirmó en DOSBox que el menú corregido se ve bien.
- **CONFIGURACIÓN.** El usuario comprobó el menú, las opciones de vídeo y la asignación de teclas. Confirmó que «TECLADO A MEDIDA» cabe en el selector del jugador 1 tras acortar el rótulo.
- **OPCIONES DE JUEGO → OPCIONES AVANZADAS.** Revisar rótulos, valores y descripciones, sobre todo las opciones con porcentajes y el número de asaltos.
- **UN JUGADOR → ELIGE PILOTO → ELIGE ROBOT.** Revisar la selección de robot y el aviso de entrada en la arena. Durante el combate, pulsar Esc para comprobar la pausa y las confirmaciones. El usuario dio por correctos los avisos y las bonificaciones de combate.
- **CLASIFICACIÓN.** Revisar que las columnas coincidan con los datos y que se vea el indicador de página.

El glosario inicial usa «piloto» para *pilot*, «robot» para *robot*, «asalto» para *round*, «agarre» para *throw*, «derribo» para *knock down*, «vitalidad» para *vitality* y «clasificación» para *scoreboard*. El usuario observó que los puntos usan coma como separador de miles. Queda localizar el formato numérico de la puntuación y revisar el recorrido hasta resultados.

## Rótulos de combate dibujados en sprites

- **ASALTO** se aplicó a las cinco arenas y el usuario confirmó que se ve bien en DOSBox tras ajustar los colores. La animación 7 aporta el número por separado.
- **FIGHT**, **YOU WIN**, **YOU LOSE** y **READY** están localizados. Queda preparar sus versiones en castellano y comprobar la secuencia en DOSBox. Para **READY**, probar un combate a un solo asalto. Para **YOU LOSE**, comprobar cuándo aparece en DOS.
- Conservar la transparencia, la posición, la duración y los colores del rótulo original. El procedimiento actual está en la [investigación técnica](INVESTIGACION_TRADUCCION.md#rótulos-gráficos-de-combate). Incorporar los recursos gráficos al procedimiento de entrega y restauración en la fase final.
- En la fase 6, inventariar los demás rótulos dibujados que sigan en inglés y registrar su pantalla, recurso y estado.

## Criterios de traducción y revisión

- Usar español de España, con frases breves en la interfaz y un tono que conserve el registro y el humor de cada personaje. Mantener el título, los nombres propios y las siglas del juego como criterio inicial.
- Editar en UTF-8 la columna **Castellano** del [catálogo de traducciones](TRADUCCIONES.csv). La primera columna conserva el inglés y el orden de las filas identifica el índice dentro de `ENGLISH.DAT`. Registrar el contexto y el estado de revisión en las notas de cada lote. Las entradas pendientes conservan el original al preparar lotes parciales.
- Mantener el orden de las entradas y proteger parámetros, marcas de formato, terminadores y espacios significativos. Ajustar la redacción al ancho y alto reales de cada pantalla.
- Cerrar cada lote con cambios revisables, una compilación para la copia de pruebas y una lista de pantallas revisadas en DOSBox. Registrar las incidencias y el procedimiento para volver al lote anterior.
