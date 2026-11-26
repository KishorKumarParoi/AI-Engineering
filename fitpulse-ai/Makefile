.PHONY: all setup test run-backend run-mobile deploy clear keystore publish-android

all: test

setup:
	@echo "Installing mobile npm dependencies..."
	cd mobile && npm install
	@echo "Setting up backend..."
	cd backend && pip install -r requirements.txt

test:
	@echo "Running backend test suite..."
	cd backend && PYTHONPATH=. pytest tests/ -v

run-backend:
	@echo "Starting FastAPI local development server..."
	cd backend && uvicorn app.main:app --reload --port 8000

run-mobile:
	@echo "Starting Expo React Native bundler..."
	cd mobile && npx expo start

deploy:
	@bash scripts/deploy.sh

clear:
	@bash scripts/clear.sh

keystore:
	@bash scripts/generate_keystore.sh

publish-android:
	@bash scripts/build_and_publish.sh
