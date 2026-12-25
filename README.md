# MuseFlow — Mobile AI Pair Programming & Coding IDE

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Flutter](https://img.shields.io/badge/Flutter-3.24+-02569B.svg?logo=flutter&logoColor=white)](https://flutter.dev)
[![Meta Model API](https://img.shields.io/badge/Meta%20Model%20API-Three--Model%20Architecture-0081FB.svg?logo=meta&logoColor=white)](backend/app/services/meta_agent.py)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

**MuseFlow** is an autonomous mobile pair-programming IDE designed for developers on the go. It pairs a native Flutter Android client (`jess_app/`) with an agentic FastAPI execution host (`backend/`) on your development machine, letting you prompt, stream live reasoning and tool activity, verify test runs, inspect unified Git diffs, and authorize commits directly from your phone.

---

## 🎯 Purpose & What Problem Does It Solve?

Software engineers away from their workstation often need to kick off bug fixes, inspect failing checks, review proposed edits, or test local previews—without opening a laptop or handing shell credentials or API keys to an untrusted phone client.

**MuseFlow** solves this by decoupling **mobile supervision** from **sandboxed host execution**:
- **Server-Side Secret Boundary:** All LLM and GitHub credentials stay strictly on your backend machine (`backend/.env`). The phone only receives scoped short-lived JWTs.
- **Contract-First Verification & Two-Gate Approvals (Gate 1 & Gate 2):** Tasks enforce plan approval (Gate 1) and block commits (`APPROVAL_REQUIRED`) if automated checks fail, verification verdicts are not `PROVEN`, or workspace boundaries are violated (Gate 2).
- **Offline Simulation Mode:** Runs deterministically with `[Simulated Voice Note]` and `[Simulated Mockup]` fallbacks even without a `MODEL_API_KEY`.

---

## 🌟 Innovation & The Three-Model Meta Architecture

```text
                      ┌──────────────────────────────────────┐
                      │        MuseFlow Mobile App           │
                      │          (Flutter / Android)         │
                      └───────┬──────────────────────┬───────┘
                              │ Push-to-Talk Voice   │ UI Suggestion Prompt
                              ▼                      ▼
┌────────────────────────────────────────────────────────────────────────────┐
│                         FastAPI Backend Service                            │
│                                                                            │
│   ┌────────────────────────┐  ┌────────────────────────┐                   │
│   │  Muse Voice Transcribe │  │       Muse Image       │                   │
│   │ muse-voice-transcribe  │  │     muse-image-1.0     │                   │
│   │          1.0           │  │                        │                   │
│   │   [Voice-to-Text]      │  │  [UI Mockup Generator] │                   │
│   └───────────┬────────────┘  └───────────┬────────────┘                   │
│               │ Populates                 │ "Code This Design"             │
│               │ Prompt                    │                                │
│               └─────────────► ◄───────────┘                                │
│                               │                                            │
│               ┌───────────────▼────────────────────────┐                   │
│               │             Muse Spark 1.3             │                   │
│               │       Primary Autonomous Agent         │                   │
│               │       (Inspect · Reason · Code)        │                   │
│               └───────────────┬────────────────────────┘                   │
│                               │                                            │
│                               ▼                                            │
│               ┌────────────────────────────────────────┐                   │
│               │      Isolated Workspace Sandbox        │                   │
│               │  Filesystem · Automated Tests · Git    │                   │
│               └───────────────┬────────────────────────┘                   │
│                               │                                            │
│                               ▼                                            │
│               ┌────────────────────────────────────────┐                   │
│               │   Two-Gate Human-in-the-Loop Review    │                   │
│               │  Gate 1 Contract -> Gate 2 Proven Diff │                   │
│               └────────────────────────────────────────┘                   │
└────────────────────────────────────────────────────────────────────────────┘
```

1. **`muse-spark-1.3` — Primary Autonomous Coding Agent:** Inspects workspace files, proposes edits, runs checks, and halts at `APPROVAL_REQUIRED` with unified Git diffs.
2. **`muse-voice-transcribe-1.0` — Conversational Voice Input:** Streams validated push-to-talk audio (`<= 15 MB`) into structured developer prompts.
3. **`muse-image-1.0` — AI UI Suggestions & Mockups:** Generates responsive design proposal cards with one-tap **"Code This Design"** dispatch.

---

## 🔒 Security & Reliability Hardening

- **Token Privacy in Streaming:** WebSocket handlers and client logs strip bearer authentication tokens from debug output.
- **Production Secret Key Enforcement:** Startup rejects default or short (< 32-char) `SECRET_KEY` values when `ENVIRONMENT` is `production` or `staging`.
- **Android Network Security Config:** `network_security_config.xml` blocks cleartext HTTP on public networks while permitting loopback development (`127.0.0.1`, `localhost`, `10.0.2.2`).
- **Sanitized Error Boundaries:** Upstream provider exceptions return generic HTTP 502/504 errors cleanly.
- **Non-Destructive Seeding:** `python scripts/setup_server.py` preserves existing repositories unless explicitly passed `--reset`.

---

## 📋 Prerequisites & Step-by-Step Installation

### Prerequisites
- **Python 3.10+** and **Git**
- **Flutter SDK 3.47+** (with Dart `>=3.13.5 <4.0.0`, see `jess_app/pubspec.lock`) for the mobile app
- **ADB** *(optional)* for USB Android port forwarding (`adb reverse tcp:8000 tcp:8000`)

### 1. Backend Setup
```bash
git clone https://github.com/SajivJess/MuseFlow.git
cd MuseFlow/backend

python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env

# Initialize SQLite database, demo account (dev@jess.dev), and sample workspace
python scripts/setup_server.py

# Start FastAPI server (loopback-bound for USB ADB security)
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 2. Mobile App Setup (`jess_app/`)
```bash
cd ../jess_app
flutter pub get

# Forward backend port if running on a USB-connected Android device:
adb reverse tcp:8000 tcp:8000

# Run app (uses http://127.0.0.1:8000/api/v1 by default; override via --dart-define)
flutter run
# For Android Emulator:
# flutter run --dart-define=MUSEFLOW_API_URL=http://10.0.2.2:8000/api/v1
```

---

## 🧭 Step-by-Step How to Use

1. **Launch Backend & Verify Health:** Confirm `http://127.0.0.1:8000/health` returns `{"status": "ok", "app": "MuseFlow Backend"}`.
2. **Sign In & Verify Connection:** Open **MuseFlow** on Android/desktop, configure the endpoint preset in **Settings** (`USB ADB 127.0.0.1:8000`, `Android Emulator 10.0.2.2:8000`, or an HTTPS tunnel), tap **Ping / Test Probe**, and sign in (local demo user: `dev@jess.dev` / `password123`, or register a new account).
3. **Open or Configure a Project:** Select an existing workspace from **Dashboard / Projects** or create one from GitHub / local path.
4. **Prompt via Text, Voice, or UI Mockups:** Type a coding task, record voice input, or generate a UI suggestion card and tap **Code This Design**.
5. **Authorize Gates 1 & 2:** Approve the agent's task contract (**Gate 1**), watch real-time file/tool/test events over WebSocket, inspect the verification verdict & Git diff, and tap **Approve & Commit** or **Request Changes** (**Gate 2**).
6. **Live Workspace Preview:** Use `host_preview` / preview controls to inspect generated HTML/JS pages right on your device.

---

## ⚙️ Environment Variables

See [.env.example](.env.example) / [backend/.env.example](backend/.env.example):

| Variable | Default | Description |
| --- | --- | --- |
| `ENVIRONMENT` | `development` | `development`, `staging`, or `production` |
| `DEBUG` | `true` | Enable OpenAPI `/docs` and reload diagnostics (`false` in prod) |
| `HOST` / `PORT` | `127.0.0.1` / `8000` | Server bind address & port |
| `DATABASE_URL` | `sqlite+aiosqlite:///./jess_dev.db` | Async SQLAlchemy URI (SQLite or `postgresql+asyncpg://...`) |
| `SECRET_KEY` | *(dev placeholder — must override in prod)* | 32+ char JWT signing secret |
| `AGENT_PROVIDER` | `meta` | `meta` or `simulated` (offline fallback) |
| `MODEL_API_KEY` | *(empty)* | Server-side Meta Model API key (triggers simulated mode if empty) |
| `META_MODEL_ID` / `META_VOICE_MODEL_ID` / `META_IMAGE_MODEL_ID` | `muse-spark-1.3`, `muse-voice-transcribe-1.0`, `muse-image-1.0` | Configured three-model IDs |
| `GITHUB_TOKEN` | *(empty)* | Optional GitHub PAT for repo discovery/cloning |
| `PUBLIC_TUNNEL_URL` | *(empty)* | Optional HTTPS tunnel origin for remote live previews |

---

## 🧪 Running Verification Suites

```bash
# Backend tests
cd backend && pytest tests/ -v

# Flutter analyzer & widget/unit tests
cd jess_app && flutter analyze && flutter test
```

---

## 📂 Repository Structure

```text
MuseFlow/
├── backend/                 # FastAPI backend, SQLAlchemy models, Alembic migrations, sandbox & Meta services
├── jess_app/                # Native Flutter client (auth, dashboard, chat timeline, diffs, voice & settings)
├── docs/                    # Architecture & hackathon demo guide
├── SERVER_README.md         # Host deployment & mobile connection guide
├── docker-compose.yml       # Container orchestration config
├── .env.example             # Root environment template
├── CONTRIBUTING.md          # Contribution guide
└── LICENSE                  # Apache License 2.0
```

---

## 🤝 Contributing & 📄 License

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

Licensed under the [Apache 2.0 License](LICENSE).
