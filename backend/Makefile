.PHONY: install run test lint format

install:
	pip install -r requirements.txt

run:
	uvicorn main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest

lint:
	black --check .
	isort --check-only .

format:
	black .
	isort .

celery-worker:
	celery -A tasks.celery_app worker --loglevel=info --concurrency=4

celery-beat:
	celery -A tasks.celery_app beat --loglevel=info
