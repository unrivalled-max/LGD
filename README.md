# LGD — DevOps & Containerization Practice

Учебный репозиторий, в котором я практикую сборку многосервисного окружения с **Docker Compose**, **Nginx** в роли reverse proxy, **PostgreSQL** и автоматизацию проверок через **GitHub Actions**.

## Архитектура

```text
Client (:80)
    │
    ▼
nginx (nginx:alpine)
    │
    ▼
app (Python / :8080) ───▶ db (postgres:16)


## Запуск локально
```bash```
git clone [https://github.com/unrivalled-max/LGD.git](https://github.com/unrivalled-max/LGD.git)
cd LGD
docker compose up --build
