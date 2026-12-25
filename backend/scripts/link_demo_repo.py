import datetime
import os
import sqlite3
import uuid
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.environ.get("MUSEFLOW_DB_PATH", str(BASE_DIR / "jess_dev.db")))
WS_PATH = os.environ.get(
    "DEMO_WORKSPACE_PATH",
    str(BASE_DIR / "workspaces_data" / "demo_repo"),
)

conn = sqlite3.connect(str(DB_PATH))
c = conn.cursor()

# 1. Update demo project workspace path if present
c.execute("UPDATE projects SET workspace_path = ? WHERE name = 'sample-project'", (WS_PATH,))
print("Updated sample-project rows:", c.rowcount)

# 2. Add Calculator Demo Repo for local dev@jess.dev if present
user = c.execute("SELECT id FROM users WHERE email = 'dev@jess.dev'").fetchone()
if user:
    user_id = user[0]
    exists = c.execute(
        "SELECT id FROM projects WHERE name = 'Calculator Demo Repo' AND user_id = ?",
        (user_id,),
    ).fetchone()
    if not exists:
        proj_id = uuid.uuid4().hex
        now = datetime.datetime.utcnow().isoformat()
        c.execute(
            """
            INSERT INTO projects (id, user_id, name, description, source_type, default_branch, workspace_path, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                proj_id,
                user_id,
                "Calculator Demo Repo",
                "Demonstration repo for autonomous test failure diagnosis and repair",
                "local",
                "master",
                WS_PATH,
                now,
                now,
            ),
        )
        print("Created Calculator Demo Repo project:", proj_id)
    else:
        c.execute("UPDATE projects SET workspace_path = ? WHERE id = ?", (WS_PATH, exists[0]))
        print("Updated existing Calculator Demo Repo project:", exists[0])

conn.commit()
conn.close()
