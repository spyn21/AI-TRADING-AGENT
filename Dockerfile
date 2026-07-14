FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

ENV PYTHONUNBUFFERED=1

# Use PORT env var if provided by the host
CMD ["sh", "-c", "uvicorn web:app --host 0.0.0.0 --port ${PORT:-8000}"]
