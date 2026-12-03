@echo off
TITLE Airflow Webserver Runner (Port 8088)
echo ===============================================================================
echo                STARTING AIRFLOW WEBSERVER ON PORT 8088
echo ===============================================================================
echo Airflow URL: http://localhost:8088
echo.

set AIRFLOW_PORT=8088
set AIRFLOW__WEBSERVER__WEB_SERVER_PORT=8088
set AIRFLOW__WEBSERVER__BASE_URL=http://localhost:8088

if exist "docker-compose.yml" (
    docker compose up airflow-webserver airflow-scheduler
) else (
    airflow webserver -p 8088
)

pause
