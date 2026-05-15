FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY main.py .
COPY bank_account.py .

EXPOSE 8000

CMD ["fastapi", "run", "main.py", "--port", "8000"]