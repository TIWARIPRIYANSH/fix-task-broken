FROM python:3.11-slim@sha256:8f64a0661c4862abf5766d7f9fa0fbb89762da31e4ca8bded94c2fb28be3eb24

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
