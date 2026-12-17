FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

CMD ["sh", "-c", "echo ''; echo '=================================================='; echo ' САЙТ КЛИЕНТА (открыть в браузере):'; echo ' https://andreybl2006.github.io/tournament-pairing-client/'; echo ' В поле сервера введите: http://127.0.0.1:8000'; echo '=================================================='; echo ''; uvicorn app.main:app --host 0.0.0.0 --port 8000"]