# Plan de traducción de One Must Fall 2097

El objetivo es jugar al original de DOS en DOSBox con los textos en español de España. El juego ya arranca en esta instalación. Cada fase entregará un bloque que se pueda revisar en el juego antes de seguir con el siguiente. La [investigación técnica](INVESTIGACION_TRADUCCION.md) recoge las comprobaciones sobre los archivos y el método propuesto.

## Fases

| Fase | Trabajo y entregable | Criterio de cierre |
| --- | --- | --- |
| 0. Preparación | Identificar la versión en pantalla, registrar las huellas de los archivos, preparar una copia de trabajo y hacer un inventario por recurso y pantalla. | La copia arranca en DOSBox y hay un mapa inicial de los textos, con los de origen incierto marcados para investigar. |
| 1. Prueba técnica | Preparar un lector y un generador del `ENGLISH.DAT` local. Probar un rótulo corto, un texto de ayuda con formato y el repertorio español en las dos fuentes. | Una reconstrucción sin cambios coincide byte a byte. La variante de prueba arranca, muestra las cadenas en su sitio y permite restaurar el original. Queda registrada la correspondencia entre caracteres, bytes y glifos. |
| 2. Interfaz y combate | Traducir menús, opciones, selección de piloto y robot, mensajes de combate, resultados y marcadores visibles. Fijar el glosario con este primer lote. | Se recorren los menús y se juega una partida hasta los resultados. Se revisan cortes, alineación, indicadores y valores variables. |
| 3. Ayuda y controles | Traducir la ayuda integrada, instrucciones, movimientos y consejos. | Se revisan todas las páginas en pantalla, con sus saltos de línea, formato y referencias a teclas. |
| 4. Arcade y narrativa | Traducir biografías, diálogos, noticias y finales que aparezcan durante el modo arcade. | Se comprueban las variantes accesibles y se registra cómo activar cada escena. Las que queden sin reproducir figuran como pendientes. |
| 5. Torneos | Traducir selección, taller, mejoras, avisos, descripciones, diálogos y desenlaces de los cuatro torneos. Revisar qué cadenas proceden de los `.TRN`. | Se verifica el flujo de inscripción, combate y guardado y carga en cada torneo, con partidas nuevas y partidas previas de prueba cuando proceda. |
| 6. Textos restantes | Rastrear el inglés que quede visible. Inventariar por separado la configuración externa, el multijugador en red, los manuales y el texto dibujado en imágenes. Acordar qué utilidades y documentación se incorporan. | Cada texto residual queda localizado y resuelto o registrado con su alcance y motivo. |
| 7. Prueba final y entrega | Generar el paquete para la edición validada, con instrucciones de instalación y restauración, lista de archivos y registro de cobertura. | Se instala sobre una copia limpia y se repiten las rutas principales en DOSBox. Se verifican las huellas de los archivos restaurados. |

## Estado de la prueba técnica

- Reconstrucción sin cambios de `ENGLISH.DAT` verificada byte a byte.
- Arranque de `prueba_translate` mediante `run_translate.bat` confirmado por el usuario en DOSBox Staging. El menú principal muestra «SALIR» en lugar de «QUIT».
- Queda pendiente probar un texto de ayuda con formato, comprobar los caracteres españoles en ambas fuentes y verificar la restauración.

## Criterios de traducción y revisión

- Usar español de España, con frases breves en la interfaz y un tono que conserve el registro y el humor de cada personaje. Mantener el título, los nombres propios y las siglas del juego como criterio inicial.
- Trabajar en UTF-8 durante la edición. Registrar por entrada el recurso, el índice, la descripción, el original, la traducción, el contexto y el estado de revisión. Permitir que un lote parcial conserve el original en las entradas pendientes.
- Mantener el orden de las entradas y proteger parámetros, marcas de formato, terminadores y espacios significativos. Ajustar la redacción al ancho y alto reales de cada pantalla.
- Cerrar cada lote con cambios revisables, una compilación para la copia de pruebas y una lista de pantallas revisadas en DOSBox. Registrar las incidencias y el procedimiento para volver al lote anterior.

La entrega de esta etapa consiste únicamente en estos documentos. La preparación de la copia, las herramientas y la traducción empiezan en fases posteriores.
