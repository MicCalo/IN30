# docker build -t health-report .
# docker run --rm health-report

FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY *.py .
CMD ["python", "health_report.py"]