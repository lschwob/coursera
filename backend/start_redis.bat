@echo off
echo Starting Redis with Docker...
echo.
echo If Docker is not running, please start Docker Desktop first.
echo.
docker run -d -p 6379:6379 --name coursera-redis redis:7-alpine

echo.
echo Redis should be running on localhost:6379
echo.
echo To stop Redis: docker stop coursera-redis
echo To remove Redis: docker rm coursera-redis
echo.
pause
