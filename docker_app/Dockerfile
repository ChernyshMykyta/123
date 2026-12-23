FROM alpine:3.20
RUN apk add --no-cache python3 py3-pip
WORKDIR /app
COPY app.py /app/app.py
RUN pip install --no-cache-dir --break-system-packages flask
EXPOSE 5000
CMD ["python3", "/app/app.py"]
