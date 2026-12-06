@echo off
chcp 65001 >nul
rem Запуск сайта на любом компьютере с Windows: двойной щелчок по этому файлу.
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Нужен Python 3.12 или новее: https://www.python.org/downloads/
  echo При установке отметьте галочку "Add python.exe to PATH".
  pause
  exit /b 1
)
if not exist .venv (
  echo Первый запуск: создаю окружение и ставлю библиотеки, это займет минуту...
  py -3 -m venv .venv
  .venv\Scripts\python -m pip install -q -r requirements.txt
)
.venv\Scripts\python manage.py migrate -v0
.venv\Scripts\python manage.py import_tesera --offline
echo.
echo Сайт открывается в браузере: http://127.0.0.1:8000/games/
echo Чтобы остановить сайт, закройте это окно.
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:8000/games/"
.venv\Scripts\python manage.py runserver
