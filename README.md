# Tournament Pairing Server

Серверное приложение для жеребьёвки соперников в турнирах (круговая система). 
Написано на Python (FastAPI).

## 📖 Документация
Документация API (Swagger UI) доступна по ссылке:
👉 [https://andreybl2006.github.io/tournament-pairing-server/](https://andreybl2006.github.io/tournament-pairing-server/)

## 🐳 Docker
Образ сервера опубликован в GitHub Packages и доступен для скачивания без авторизации.

**Запуск контейнера:**
```bash
docker run -p 8000:8000 ghcr.io/andreybl2006/tournament-pairing-server/pairing-server:latest