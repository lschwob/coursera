@echo off
echo Checking if Redis is running...
echo.

docker ps | findstr "coursera-redis"
if %errorlevel% equ 0 (
    echo Redis is running!
) else (
    echo Redis is NOT running.
    echo Run .\start_redis.bat to start Redis
)

echo.
pause
