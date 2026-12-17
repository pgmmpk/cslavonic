test: .venv
	.venv/bin/pytest -q

wheel: .venv
	.venv/bin/python -m build

.venv: pyproject.toml
	python3 -m venv .venv
	.venv/bin/pip install -q -e . pytest build
	touch .venv

.PHONY: test wheel
