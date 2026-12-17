test:
	uv run pytest -q

wheel:
	uv build

.PHONY: test wheel
