FROM python:3.13.5-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 
COPY algorithms.py .
COPY main.py .
COPY schemas.py .
COPY service.py .
COPY metrics.py .
EXPOSE 8001
CMD ["python", "-m", "uvicorn", "main:app", "--port", "8001", "--host","0.0.0.0"]