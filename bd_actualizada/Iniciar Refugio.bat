@echo off
cd /d "%~dp0"
set "REFUGIO_DB_HOST=localhost"
set "REFUGIO_DB_PORT=3306"
set "REFUGIO_DB_NAME=refugio_db"
rem Usuario limitado para las cuentas registradas desde la pagina:
set "REFUGIO_APP_USER=app_usuario"
set "REFUGIO_APP_PASSWORD=usuario1234"
python -m streamlit run "%~dp0refugio_bd.py"
if errorlevel 1 pause
