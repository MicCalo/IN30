# docker build -t health-report .
# docker run --rm health-report

FROM python:3.13-slim
WORKDIR /app
COPY *.py .
CMD ["python", "health_report.py"]