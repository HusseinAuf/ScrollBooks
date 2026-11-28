# Repository Guidelines

## Project Structure

- `backend/api/` contains the Django REST Framework backend. `books/` handles the catalog, carts, orders, and payments, `users/` handles accounts and authentication, and `core/` contains shared API utilities. Keep migrations and tests in the app that owns them. Django settings live in `backend/api/api/settings/`.
- `frontend/src/` contains the React and TypeScript app. Keep domain screens in `features/`, reusable UI in `components/`, and API calls in `services/api/`. Put imported assets in `src/assets/` and public files in `frontend/public/`.

## Build, Test, and Development

- Create the external network once with `docker network create scrollbooks-network`. Configure a local `.env` with development credentials and `ENV_MODE=development` to include backend test dependencies.
- Run `docker compose up --build` from the root to build and start the stack. The API listens on port 8000 and the Vite frontend on port 3000.
- Run `docker compose exec -w /home/scrollbooks/api api pytest` for the backend suite. Append `books/tests/api/v1/test_views.py` to focus on book endpoints.
- Run `npm ci` in `frontend/` to install dependencies and `npm run build` to build the UI. Use `npm run lint`, `npm run format:check`, and `npm run type-check` to check frontend changes.

## Coding Style

Use four spaces and `snake_case` in Python. Keep serializer validation and permission checks consistent with neighboring endpoints. Use two spaces in TypeScript, PascalCase for React components, and camelCase for functions and variables. Run `pre-commit install` from the root to enable Ruff linting, import sorting, formatting, and Prettier hooks.

## Testing

Use pytest with pytest-django. Follow the existing `test_*.py` and `test_*` method naming, and reuse app factories. Cover success, validation failures, and permissions when behavior changes. Mock Stripe and other external services. CI reports backend coverage without a configured minimum.

## Commits and Pull Requests

Codex-created commits must use the subject format `<type>(<optional scope>): <description>`. Omit the parentheses when there is no scope. Keep the description short and descriptive. Examples include `test(books): update unit tests` and `chore: migrate development environment to WSL2`.

In pull requests, explain the behavior change, list verification commands, link the issue when applicable, and include screenshots for visible UI changes.

## Security

Keep credentials out of Git and run tests against local services. Verify Stripe webhook signatures and keep payment handlers idempotent.
