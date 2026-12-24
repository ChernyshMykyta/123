FROM python:3.11-slim

WORKDIR /app

COPY . .

ENV TICKETS_STORAGE=/data/tickets.json

CMD ["python3", "app.py"]
