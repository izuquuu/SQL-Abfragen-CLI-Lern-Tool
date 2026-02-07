FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1

# Kopiere Projektdateien
COPY . /app

# Installiere Abhängigkeiten falls vorhanden
RUN if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi

# Beim Containerstart: init DB und dann start des CLI-Programms
CMD ["python", "entrypoint.py"]
