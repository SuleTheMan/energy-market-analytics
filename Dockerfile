FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY api.py .
COPY database.py .
COPY models.py .

ENV MPLBACKEND=Agg

CMD ["python", "main.py"]