FROM python:3.12-slim

# Install tools investigasi (lsof wajib untuk tantangan ini)
RUN apt-get update && apt-get install -y lsof procps && rm -rf /var/lib/apt/lists/*

WORKDIR /app
RUN mkdir -p /app/logs

COPY main.py .

# Jalankan script hantu di background agar container tidak exit
CMD ["python3", "main.py"]