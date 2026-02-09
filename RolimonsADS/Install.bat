@echo off

echo Verifique se seu computador tem Python 3 instalado.
echo Caso nao tenha, a execucao nao funcionara.

timeout /t 5

echo.
echo Instalando dependencias...
echo.

if exist requirements.txt (
  echo Usando requirements.txt...
  pip install -r ../requirements.txt
) else (
  echo Instalando manualmente...
  pip install requests
  pip install discord-webhook
)

timeout /t 3
cls

echo.
echo Instalado com sucesso!
echo Criado por yTz 1000
echo.
timeout /t 5

exit
