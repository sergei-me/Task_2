🚀 API testting project Stellar Burgers

Этот проект содержит автоматические тесты для API сервиса Stellar Burgers.
Тесты написаны на Python + Pytest, с использованием Allure для формирования отчётов.

📂 Структура проекта
TASK_2/
│── allure-report/        # Сформированный Allure-отчёт
│── allure-results/       # Результаты прогона тестов
│── helpers/              # Вспомогательные файлы
│   ├── api_client.py     # Клиент для работы с API
│   └── urls.py           # Базовые URL и эндпоинты
│
│── tests/                # Папка с тестами
│   ├── test_create_order.py
│   ├── test_create_user.py
│   ├── test_get_user_orders.py
│   ├── test_login_user.py
│   ├── test_update_user.py
│   └── conftest.py       # Фикстуры (создание пользователя, клиент API)
│
│── .venv/                # Виртуальное окружение
│── requirements.txt      # Зависимости проекта
└── README.md             # Документация проекта

🛠 Используемые технологии
Технология	Назначение
Python 3.13	Язык разработки
Pytest	Фреймворк для тестирования
Requests	HTTP-запросы
Allure	Отчёты о тестировании
Allure-pytest	Интеграция Allure и Pytest
▶️ Как запустить проект
1. Клонировать репозиторий
git clone <URL_вашего_проекта>
cd TASK_2

2. Создать и активировать виртуальное окружение
python -m venv .venv
.venv\Scripts\activate     # Windows

3. Установить зависимости
pip install -r requirements.txt

✅ Запуск тестов

Запуск тестов с сохранением результатов для Allure:

pytest --alluredir=allure-results

📊 Формирование и просмотр Allure-отчёта
Сгенерировать отчёт
allure generate allure-results -o allure-report --clean

Открыть отчёт в браузере
allure open allure-report

Быстрый запуск (генерация + открытие)
allure serve allure-results

📦 Что проверяем
Авторизация и пользователи

Создание пользователя

Логин пользователя

Обновление данных пользователя

Получение заказов авторизованного пользователя

Ошибки на запросы без авторизации

Заказы

Создание заказа с валидными и невалидными данными

Создание заказа без авторизации

✨ Автор

Студент яндекс-практикума: Сергей Межов, 25 группа
Курс: Автоматизатор тестирования Python