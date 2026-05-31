.PHONY: help install dev eval test lint clean

help:
	@echo "Comandos disponibles:"
	@echo "  make install   instala dependencias (uv sync o pip)"
	@echo "  make dev       corre tu pipeline en modo desarrollo (definilo vos)"
	@echo "  make test      corre pytest"
	@echo "  make judge     (opcional) corre tu judge extendido contra outputs malos"
	@echo "  make lint      corre ruff check"
	@echo "  make clean     borra caches y artefactos temporales"

install:
	@command -v uv >/dev/null 2>&1 && uv sync || pip install -e ".[dev]"

dev:
	python pipeline.py

test:
	pytest -v

eval:
	python pipeline.py --eval

lint:
	ruff check .

clean:
	rm -rf __pycache__ .pytest_cache .ruff_cache *.egg-info dist build .venv
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
