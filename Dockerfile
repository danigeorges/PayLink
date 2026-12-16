FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app

# The backend source bundle is versioned in the repository root.
COPY backend-src.tar.xz /tmp/backend-src.tar.xz
RUN python -c "import tarfile; tarfile.open('/tmp/backend-src.tar.xz', 'r:xz').extractall('/app', filter='data')" \
    && rm /tmp/backend-src.tar.xz \
    && pip install --no-cache-dir .

EXPOSE 8000

CMD ["uvicorn", "paylink.main:app", "--host", "0.0.0.0", "--port", "8000"]
