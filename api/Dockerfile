FROM python:3.13.5-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 
COPY main.py schemas.py . 
EXPOSE 8000
CMD ["python","-m", "uvicorn", "main:app", "--port", "8000", "--host","0.0.0.0"]
