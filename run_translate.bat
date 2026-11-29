@echo off
setlocal
set "DOSBOX=%~dp0..\..\..\Emulators\dosbox-staging\dosbox-staging-v0.83.0\dosbox.exe"
set "GAME_DIR=%~dp0prueba_translate"

if not exist "%DOSBOX%" (
    echo No se encuentra DOSBox Staging en "%DOSBOX%".
    exit /b 1
)
if not exist "%GAME_DIR%\OMF.EXE" (
    echo No se encuentra OMF.EXE en "%GAME_DIR%".
    exit /b 1
)

pushd "%GAME_DIR%" || exit /b 1
"%DOSBOX%" -noconsole -exit -c "mount c ." -c "c:" -c "OMF.EXE"
set "DOSBOX_EXIT=%ERRORLEVEL%"
popd
exit /b %DOSBOX_EXIT%
