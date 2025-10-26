@echo off
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Checking if Celery is installed...
python -m celery --version

echo.
echo Starting Celery worker...
python -m celery -A tasks.celery_app worker --loglevel=info --concurrency=4
pause
