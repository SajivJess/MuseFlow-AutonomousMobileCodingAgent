# Contributing to MuseFlow

Thank you for your interest in contributing to **MuseFlow**!

## Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/SajivJess/MuseFlow.git
   cd MuseFlow
   ```
2. Set up the FastAPI backend (`backend/`):
   ```bash
   cd backend
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   python scripts/setup_server.py
   ```
3. Set up the Flutter mobile client (`jess_app/`):
   ```bash
   cd jess_app
   flutter pub get
   ```

## Running Verification Checks

- **Backend suite**:
  ```bash
  cd backend
  pytest tests/ -v
  ```
- **Flutter analysis & tests**:
  ```bash
  cd jess_app
  flutter analyze
  flutter test
  ```

## Guidelines

- Keep pull requests focused and concise.
- Never commit `.env` files, `MODEL_API_KEY`, `GITHUB_TOKEN`, SQLite `.db` files, or workspace sandboxes (`workspaces_data/`).
- Preserve all security boundaries (Gate 1/Gate 2 approval checks, server-only API keys, cleartext protections, and non-destructive setup scripts).

## License

By contributing, you agree that your contributions will be licensed under the Apache License 2.0 (see [LICENSE](LICENSE)).
