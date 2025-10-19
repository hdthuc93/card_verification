FROM python:3.12.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# Create entrypoint script inline
RUN echo '#!/bin/sh\n\
python manage.py migrate --noinput\n\
exec python -m uvicorn card_verification.asgi:application --host 0.0.0.0 --port 8000' > /entrypoint.sh && \
    chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

EXPOSE 8000
