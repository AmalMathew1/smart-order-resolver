.PHONY: install train evaluate test lint run demo clean

install:
	pip install -r requirements.txt
	python -m spacy download en_core_web_sm

train:
	python ml/train_intent_model.py

evaluate:
	python ml/evaluate_model.py

test:
	pytest tests/ -v --cov=app --cov-report=term-missing

lint:
	flake8 app/ tests/

run:
	python -m app.main

demo:
	python scripts/run_demo.py

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov *.egg-info
