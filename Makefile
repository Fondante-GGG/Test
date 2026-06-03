# Makefile для Arch Linux + uv + Django + Ruff

# Путь к uv (необязательно, если uv в PATH)
UV=uv

# Активировать виртуальное окружение
ACTIVATE=source .venv/bin/activate.fish

# Команда для запуска Django сервера
RUNSERVER=$(UV) run python manage.py runserver

# Команда линтера Ruff
LINT=$(UV) run ruff check .

# Автоформатирование кода Ruff
FORMAT=$(UV) run ruff format .

# Синхронизация зависимостей uv
SYNC=$(UV) sync

# Установка всех зависимостей проекта
deps:
	$(SYNC)

# Запуск Django сервера
run:
	$(RUNSERVER)

# Линтинг проекта
lint:
	$(LINT)

# Авто-форматирование кода
format:
	$(FORMAT)

# Полный workflow для разработки
dev: deps lint run

