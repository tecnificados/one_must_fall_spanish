@echo off
setlocal
set "ORIGINAL=%~dp0"
set "PRUEBA=%ORIGINAL%prueba_translate"

if not exist "%PRUEBA%\OMF.EXE" (
    echo No se encuentra la instalacion de prueba en "%PRUEBA%".
    exit /b 1
)

for %%F in (ENGLISH.DAT GRAPHCHR.DAT CHARSMAL.DAT) do (
    if not exist "%ORIGINAL%%%F" (
        echo Falta el archivo original %%F.
        exit /b 1
    )
)

for %%F in (ENGLISH.DAT GRAPHCHR.DAT CHARSMAL.DAT) do (
    copy /b /y "%ORIGINAL%%%F" "%PRUEBA%\%%F" >nul
    if errorlevel 1 (
        echo No se pudo restaurar %%F. Cierra DOSBox y vuelve a intentarlo.
        exit /b 1
    )
    fc /b "%ORIGINAL%%%F" "%PRUEBA%\%%F" >nul
    if errorlevel 1 (
        echo No se pudo verificar %%F.
        exit /b 1
    )
)

echo Archivos originales restaurados y verificados en la copia de prueba.
echo Abre run_translate.bat y comprueba que el menu muestra QUIT.
exit /b 0
