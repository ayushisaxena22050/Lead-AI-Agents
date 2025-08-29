.PHONY: install run train replay test clean venv reset

venv:
	uv venv .venv
	@echo "✅ Virtual environment created in .venv"
	@echo "👉 Run: source .venv/bin/activate"

install:
	uv pip install -e .

run:
	PYTHONPATH=src uv run run_crew

train:
	uv run train $(iterations) $(filename)

replay:
	uv run replay $(task_id)

test:
	uv run test $(iterations) $(model)

clean:
	rm -rf __pycache__ .pytest_cache .mypy_cache .DS_Store *.pyc *.pyo

reset:
	rm -rf .venv
	make venv
	source .venv/bin/activate && make install