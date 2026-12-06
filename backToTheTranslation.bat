@echo off
setlocal
set "COMPILADOR=%~dp0doc_translate\compilar_traduccion.py"

where python.exe >nul 2>&1
if errorlevel 1 goto probar_py
python.exe -B "%COMPILADOR%"
goto comprobar

:probar_py
where py.exe >nul 2>&1
if errorlevel 1 goto sin_python
py.exe -3 -B "%COMPILADOR%"
goto comprobar

:sin_python
echo No se encuentra Python 3 para compilar la traduccion.
goto error

:comprobar
if errorlevel 1 goto error
echo Abre run_translate.bat y comprueba que el menu muestra SALIR.
exit /b 0

:error
echo No se pudo aplicar la traduccion. Cierra DOSBox y vuelve a intentarlo.
pause
exit /b 1
