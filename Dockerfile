FROM python:3.12-slim

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends sqlite3 \
    && rm -rf /var/lib/apt/lists/*
RUN python -m pip install --no-cache-dir Flask==3.1.3

COPY app.py db.py reports.py routes.py users.py schema.sql init.sql ./
COPY static/ ./static/
COPY templates/ ./templates/

RUN sqlite3 -bail database.db < schema.sql \
    && sqlite3 -bail database.db < init.sql
RUN printf '%s\n' 'import secrets' 'SECRET_KEY = secrets.token_hex(32)' > config.py

EXPOSE 5000
CMD ["python", "-m", "flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
