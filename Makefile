
project_dir := .
package_dir := app
APP_MODULE = src.main:create_app


##@ App commands
.PHONY: run
run: ## Run app
	@uv run -m src.main

.PHONY: up
up: ## Run the full stack in Docker with logs
	@docker compose up -d
	@docker compose logs -f api

.PHONY: build
build: ## Build bot image
	@docker compose build

.PHONY: stop
stop: ## Stop docker containers
	@docker compose stop

.PHONY: down
down: ## Down docker containers
	@docker compose down

.PHONY: destroy
destroy: ## Destroy docker containers
	@docker compose down -v --remove-orphans

.PHONY: logs
logs: ## Show app logs
	@docker compose logs -f api

.PHONY: build-up
build-up: ## Rebuild and start all services in Docker
	@docker compose up --build -d 


##@ Quality
.PHONY: test
test: ## Run all tests (unit and integration) inside Docker
	@uv run pytest

.PHONY: test-unit
test-unit: ## Run only unit tests (fast, no database required)
	@uv run pytest tests/unit/

.PHONY: test-integration
test-integration: ## Run only integration tests inside Docker
	@uv run pytest tests/integration/

.PHONY: lint
lint: ## Run ruff checks
	@uv run ruff check . --fix


##@ Database
.PHONY: migration
migration: ## Make database migration
	@uv run alembic revision \
	  --autogenerate \
	  --rev-id $(shell python migrations/_get_revision_id.py) \
	  --message $(message)

.PHONY: migrate
migrate: ## Apply database migrations
	@uv run alembic upgrade head

.PHONY: downgrade
downgrade: ## Rollback the last migration
	@uv run alembic downgrade -1

.PHONY: run-db
run-db: ## Run bot database containers
	@docker compose up -d --remove-orphans db redis


