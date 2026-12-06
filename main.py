from fastapi import FastAPI

from database import create_db_and_tables
from routers import tasks

app = FastAPI(title="Task Management API")

# Cədvəllər PostgreSQL bazasında yaradılır.
# Bunun üçün PostgreSQL konteyneri işləyir olmalıdır (docker compose up -d).
create_db_and_tables()

app.include_router(tasks.router)
