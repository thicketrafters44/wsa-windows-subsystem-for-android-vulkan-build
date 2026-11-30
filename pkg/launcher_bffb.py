# WSA Windows Subsystem for Android (v3.1.1) — Portable Workspace Helper (build bffb514f)
import json
import os
import platform

APP_METADATA = {
    "name": "WSA Windows Subsystem for Android",
    "version": "v3.1.1",
    "build_id": "bffb514f",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
