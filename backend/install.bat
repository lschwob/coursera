@echo off
echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing requirements...
pip install -r requirements.txt

echo.
echo Installation complete!
echo.
echo To start the backend, run: start_backend.bat
echo To start Celery, run: start_celery.bat
pause
