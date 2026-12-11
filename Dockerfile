FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --require-hashes -r requirements.txt
COPY tienda/ tienda/
RUN useradd -r -s /bin/false appuser
USER appuser
EXPOSE 5000
CMD ["python", "-m", "flask", "--app", "tienda.web", "run", "--host", "0.0.0.0"]
