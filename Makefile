.PHONY: install test smoke regression headed report lint format

install:
	poetry install
	poetry run playwright install --with-deps chromium

test:
	poetry run pytest

smoke:
	poetry run pytest -m smoke

regression:
	poetry run pytest -m regression

headed:
	poetry run pytest --headed

report:
	poetry run pytest --html=test_results/report.html --self-contained-html

lint:
	poetry run ruff check .

format:
	poetry run ruff format .
	poetry run ruff check . --fix
