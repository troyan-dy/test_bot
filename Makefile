.PHONY: lint test

lint:
	flake8 app --select=WPS

test:
	pytest
