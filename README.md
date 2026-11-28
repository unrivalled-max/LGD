# LGD — DevOps & Containerization Practice

Учебный репозиторий, в котором я отрабатываю базовый DevOps-цикл вокруг веб-приложения: упаковку в контейнеры, описание окружения через Docker Compose и автоматические проверки в GitHub Actions.

## Чему я здесь научился
* **Контейнеризация (`Dockerfile`)**: сборка образа приложения и настройка окружения без «работает только у меня».
* **Оркестрация сервисов (`docker-compose.yml`)**: связка сервисов, портов и переменных окружения в едином конфиге.
* **CI-пайплайн (`.github/workflows/ci.yml`)**: автоматический запуск проверок и сборки при изменениях в репозитории.
* **Базовое тестирование и структура проекта**: разделение кода приложения (`app/`), зависимостей (`requirements.txt`) и тестов.

## Структура репозитория
* `app/` — код приложения
* `Dockerfile` — инструкция сборки образа
* `docker-compose.yml` — описание сервисов и локального запуска
* `.github/workflows/ci.yml` — конфигурация CI-пайплайна
* `test_1.py` — тесты
* `requirements.txt` — зависимости Python

## Запуск локально
```bash
git clone [https://github.com/unrivalled-max/LGD.git](https://github.com/unrivalled-max/LGD.git)
cd LGD
docker compose up --build
